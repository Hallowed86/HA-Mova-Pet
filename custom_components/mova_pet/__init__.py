"""Mova Pet integration."""

import asyncio
from datetime import datetime, timedelta
import logging
from pathlib import Path

from homeassistant.components import frontend, panel_custom, websocket_api
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD, Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .cloud import CloudClient, MovaAuthError, MovaBackoff, MovaError
from .const import CONF_REGION, DEFAULT_REGION, CONF_SHOW_SIDEBAR, DOMAIN, LITTERBOX, PRIME, VISIT_BACKFILL_DAYS
from .archive import ResearchArchive
from .avatars import AvatarCache
from .diagnostics import _device_snapshot
from .insights import async_get_insights, async_set_device_link
from .reference_api import PROBES

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

PLATFORMS = (Platform.SENSOR, Platform.CAMERA)
LOGGER = logging.getLogger(__name__)
PANEL_PATH = "mova-pet"
MODULE_URL = "/mova_pet_static/mova-pet.js"
ICON_MODULE_URL = "/mova_pet_static/mova-pet-icon.js"


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Serve only the packaged frontend assets."""
    assets = Path(__file__).parent / "frontend"
    await hass.http.async_register_static_paths([
        StaticPathConfig(MODULE_URL, str(assets / "mova-pet.js"), False),
        StaticPathConfig(ICON_MODULE_URL, str(assets / "mova-pet-icon.js"), False),
    ])
    frontend.add_extra_js_url(hass, ICON_MODULE_URL)
    websocket_api.async_register_command(hass, async_get_insights)
    websocket_api.async_register_command(hass, async_set_device_link)
    hass.data[DOMAIN] = {"entries_showing_sidebar": set(), "owns_panel": False}
    return True


async def _async_update_sidebar(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Apply the saved sidebar preference without restarting the entry."""
    await _async_set_sidebar(hass, entry.entry_id, entry.options.get(CONF_SHOW_SIDEBAR, True))


async def _async_set_sidebar(hass: HomeAssistant, entry_id: str, visible: bool) -> None:
    state = hass.data[DOMAIN]
    entries = state["entries_showing_sidebar"]
    if visible:
        entries.add(entry_id)
    else:
        entries.discard(entry_id)

    if entries and not state["owns_panel"]:
        if frontend.async_panel_exists(hass, PANEL_PATH):
            LOGGER.warning("Mova Pet sidebar path /%s is already registered", PANEL_PATH)
            return
        await panel_custom.async_register_panel(
            hass,
            frontend_url_path=PANEL_PATH,
            webcomponent_name="mova-pet-panel",
            sidebar_title="MOVA Pet",
            sidebar_icon="mova_pet:logo",
            module_url=MODULE_URL,
        )
        state["owns_panel"] = True
    elif not entries and state["owns_panel"]:
        frontend.async_remove_panel(hass, PANEL_PATH)
        state["owns_panel"] = False


class MovaCoordinator(DataUpdateCoordinator[dict[str, dict]]):
    """Share one cloud snapshot across entities and diagnostics."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__(hass, LOGGER, name=DOMAIN, config_entry=entry,
                         update_interval=timedelta(minutes=5))
        self._backfill_task = None
        self._backfill_retry_after = {}
        self.archive = ResearchArchive(hass, entry.entry_id)
        self.avatars = AvatarCache(hass, entry.entry_id)
        self.probe_store = Store(hass, 1, f"mova_pet.probes.{entry.entry_id}", private=True)
        self.client = CloudClient(async_get_clientsession(hass), entry.data[CONF_EMAIL],
                                  entry.data[CONF_PASSWORD], hass.config.time_zone,
                                  entry.data.get(CONF_REGION, DEFAULT_REGION))

    async def _async_update_data(self) -> dict[str, dict]:
        try:
            data = await self.client.snapshot()
            avatar_references = {}
            for did, device in data.items():
                references = device.pop("avatar_references", {})
                for identifier, reference in references.items():
                    if reference or identifier not in avatar_references:
                        avatar_references[identifier] = reference
                await self.archive.record(
                    did, _device_snapshot(device), visit_pets=device.get("visit_pets", ()),
                    profiles=device.get("pet_profiles"),
                )
            if avatar_references:
                await self.avatars.refresh(self.client.session, avatar_references)
            if self._backfill_task is None or self._backfill_task.done():
                self._backfill_task = self.config_entry.async_create_background_task(
                    self.hass, self._backfill_visits(data), "MOVA Pet visit backfill",
                )
            return data
        except MovaAuthError as error:
            raise ConfigEntryAuthFailed(str(error)) from None
        except MovaError as error:
            raise UpdateFailed(str(error)) from None


    async def _backfill_visits(self, data):
        """Fill recent history in the background, pacing reads across the account."""
        now = datetime.now(self.client.zone)
        today = now.date()
        earliest = today - timedelta(days=VISIT_BACKFILL_DAYS)
        self._backfill_retry_after = {
            key: until for key, until in self._backfill_retry_after.items() if until > now
        }
        attempted = False
        for offset in range(2, VISIT_BACKFILL_DAYS + 1):
            day = today - timedelta(days=offset)
            for did, device in data.items():
                if device["model"] not in (LITTERBOX, PRIME) or "error" in device:
                    continue
                checked = self.archive.data[did].get("visit_days_checked", ())
                target = (did, day.isoformat())
                if target[1] in checked or target in self._backfill_retry_after:
                    continue
                if attempted:
                    await asyncio.sleep(12)
                attempted = True
                try:
                    visits = await self.client.historical_visits(did, day)
                    await self.archive.backfill_visits(did, day, visits, earliest)
                except (MovaAuthError, MovaBackoff):
                    return
                except (MovaError, OSError):
                    self._backfill_retry_after[target] = datetime.now(self.client.zone) + timedelta(hours=1)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Load one account."""
    coordinator = MovaCoordinator(hass, entry)
    await coordinator.archive.load()
    await coordinator.avatars.load()
    cursors = await coordinator.probe_store.async_load()
    if isinstance(cursors, dict):
        coordinator.client._probe_cursor.update({
            did: index for did, index in cursors.items()
            if type(index) is int and 0 <= index < len(PROBES)
        })
    coordinator.client.save_probe_cursor = coordinator.probe_store.async_save
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    await _async_update_sidebar(hass, entry)
    entry.async_on_unload(entry.add_update_listener(_async_update_sidebar))
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload one account."""
    if not await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        return False
    await _async_set_sidebar(hass, entry.entry_id, False)
    return True
