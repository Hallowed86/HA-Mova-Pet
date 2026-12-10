"""Experimental on-demand NutriPal camera using the installed XP2P runtime."""
from __future__ import annotations

import asyncio
from contextlib import suppress
import importlib
import logging
from pathlib import Path
import secrets
import socket
import time
from urllib.parse import urlsplit

from aiohttp import ClientSession, ClientTimeout, web
from homeassistant.components.camera import Camera, CameraEntityFeature
from homeassistant.helpers.device_registry import DeviceInfo

from .const import DOMAIN
from .device_profiles import profile

_LOGGER = logging.getLogger(__name__)
_ROOT = Path('/config/.storage/dreame_lawn_mower/xp2p-runtime/runtime-v1-aarch64')
_MODULE = 'custom_components.dreame_lawn_mower.dreame_lawn_mower_client'


def _runtime():
    """Use the locally installed reference, without copying proprietary assets."""
    host = importlib.import_module(_MODULE + '.xp2p_host_runtime')
    config = importlib.import_module(_MODULE + '.xp2p_config')
    models = importlib.import_module(_MODULE + '.models')
    assets = host.DreameLawnMowerXp2pHostAssets(
        worker_path=_ROOT / 'bin/dreame-xp2p-host-runner',
        linker_path=_ROOT / 'bin/linker64',
        library_path=_ROOT / 'lib/libiot_video_demo.so',
        library_search_paths=(_ROOT / 'lib', _ROOT / 'lib/bionic'),
    )
    assets.validate()
    return host.DreameLawnMowerXp2pHostRuntime(
        assets, startup_timeout=30,
        config_fetcher=lambda _: config.DreameLawnMowerXp2pDeviceConfig(),
    ), models.DreameLawnMowerCameraStreamRuntimeInputs


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = entry.runtime_data
    entities = []
    for did, device in coordinator.data.items():
        device_profile = profile(device.get('model'))
        if device_profile.video:
            entities.append(NutriPalCamera(coordinator, did, device_profile.name))
    async_add_entities(entities)


class NutriPalCamera(Camera):
    """Expose a dormant loopback FLV endpoint to HA's native stream integration."""
    _attr_has_entity_name = True
    _attr_translation_key = 'live_video'
    _attr_supported_features = CameraEntityFeature.STREAM | CameraEntityFeature.ON_OFF
    _attr_is_on = True
    _attr_brand = 'MOVA'
    _attr_icon = 'mdi:video-wireless-outline'

    def __init__(self, coordinator, did, model_name):
        super().__init__()
        self.coordinator = coordinator
        self.did = did
        self._attr_unique_id = f'{did}_live_video'
        self._attr_model = model_name
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, did)}, manufacturer='MOVA', model=model_name, name=model_name
        )
        self._runner = None
        self._url = None
        self._listener_lock = asyncio.Lock()
        self._reader_lock = asyncio.Lock()
        self._image_lock = asyncio.Lock()
        self._active_task = None
        self._next_start = 0.0
        self._image = None
        self._image_at = 0.0
        self._closed = False
        self._status = 'idle'

    @property
    def extra_state_attributes(self):
        return {'video_status': self._status, 'provider': 'tx', 'experimental': True}

    def _set_status(self, status):
        self._status = status
        if self.hass is not None and not self._closed:
            self.async_write_ha_state()

    async def stream_source(self):
        """Discovery never opens a camera or contacts MOVA."""
        async with self._listener_lock:
            if self._closed or not self.is_on:
                return None
            if self._url:
                return self._url
            path = '/' + secrets.token_urlsafe(32) + '.flv'
            app = web.Application()
            app.router.add_get(path, self._serve, allow_head=False)
            runner = web.AppRunner(app, access_log=None, shutdown_timeout=2)
            await runner.setup()
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            try:
                sock.bind(('127.0.0.1', 0))
                port = sock.getsockname()[1]
                await web.SockSite(runner, sock).start()
            except BaseException:
                sock.close()
                await runner.cleanup()
                raise
            self._runner = runner
            self._url = f'http://127.0.0.1:{port}{path}'
            return self._url

    async def _serve(self, request):
        if self._closed or not self.is_on or self._reader_lock.locked() or time.monotonic() < self._next_start:
            return web.Response(status=503)
        async with self._reader_lock:
            self._active_task = asyncio.current_task()
            runtime = session = startup = None
            response = None
            try:
                self._set_status('connecting')
                runtime, inputs_type = await self.hass.async_add_executor_job(_runtime)
                credentials = await self.coordinator.client.video_credentials(self.did)
                inputs = inputs_type(source='mova_pet', did=self.did, **credentials)
                def start():
                    return runtime.start_live_stream(inputs, command_timeout_us=5000000,
                        device_status_attempts=1, device_status_retry_interval=1,
                        delegate_attempts=1, delegate_retry_interval=1)
                self.coordinator.client.camera_counts['start_attempts'] += 1
                startup = asyncio.ensure_future(self.hass.async_add_executor_job(start))
                session = await asyncio.shield(startup)
                self.coordinator.client.camera_counts["sessions_started"] += 1
                url = urlsplit(session.stream_url)
                if url.scheme != 'http' or url.hostname not in ('127.0.0.1', 'localhost', '::1') or url.username or url.password:
                    raise ValueError('Non-local native stream')
                if self._closed or not self.is_on or request.transport is None or request.transport.is_closing():
                    return web.Response(status=503)
                async with ClientSession(timeout=ClientTimeout(total=600, sock_connect=5, sock_read=15), trust_env=False) as http:
                    async with http.get(session.stream_url, allow_redirects=False) as upstream:
                        if upstream.status != 200:
                            raise ValueError('Native media source failed')
                        response = web.StreamResponse(headers={'Content-Type':'video/x-flv', 'Cache-Control':'no-store'})
                        await response.prepare(request)
                        self._set_status('streaming')
                        async for chunk in upstream.content.iter_chunked(65536):
                            if self._closed or not self.is_on or request.transport is None or request.transport.is_closing():
                                break
                            async with asyncio.timeout(10):
                                await response.write(chunk)
                return response
            except asyncio.CancelledError:
                raise
            except (ConnectionResetError, BrokenPipeError):
                return response or web.Response(status=503)
            except Exception as err:
                self._set_status('error')
                _LOGGER.warning('NutriPal camera request ended: %s', type(err).__name__)
                return response or web.Response(status=503)
            finally:
                try:
                    if startup is not None and session is None:
                        # Cancellation of the HTTP waiter must not orphan the native worker.
                        with suppress(Exception):
                            session = await asyncio.shield(startup)
                            self.coordinator.client.camera_counts["sessions_started"] += 1
                    if session is not None:
                        self.coordinator.client.camera_counts["stop_attempts"] += 1
                        await self.hass.async_add_executor_job(runtime.stop_live_stream, session)
                        self.coordinator.client.camera_counts["stop_returned"] += 1
                except Exception as err:
                    self.coordinator.client.camera_counts['stop_errors'] += 1
                    _LOGGER.warning('NutriPal camera cleanup: %s', type(err).__name__)
                finally:
                    self._next_start = time.monotonic() + 60
                    self._active_task = None
                    if self._status != 'error':
                        self._set_status('idle')

    async def async_camera_image(self, width=None, height=None):
        """Use HA's shared decoder; throttle preview requests, no image files."""
        if not self.is_on or self._closed:
            return None
        async with self._image_lock:
            if time.monotonic() - self._image_at < 120:
                return self._image
            self._image_at = time.monotonic()
            try:
                async with asyncio.timeout(60):
                    stream = await self.async_create_stream()
                    if stream is not None:
                        image = await stream.async_get_image(width=width, height=height, wait_for_next_keyframe=True)
                        if image and len(image) <= 5 * 1024 * 1024:
                            self._image = image
            except Exception as err:
                _LOGGER.debug('NutriPal still image: %s', type(err).__name__)
            return self._image

    async def _stop(self):
        # Stop active HTTP ownership before tearing down the loopback listener.
        task = self._active_task
        if task is not None and not task.done():
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
        stream = self.stream
        if stream is not None:
            self.stream = None
            with suppress(Exception):
                await stream.stop()
        async with self._listener_lock:
            if self._runner is not None:
                await self._runner.cleanup()
                self._runner = None
                self._url = None
        self._image = None
        self._image_at = 0.0
        self._set_status('idle')

    async def async_turn_off(self):
        self._attr_is_on = False
        await self._stop()
        self.async_write_ha_state()

    async def async_turn_on(self):
        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_will_remove_from_hass(self):
        self._closed = True
        await self._stop()
        await super().async_will_remove_from_hass()
