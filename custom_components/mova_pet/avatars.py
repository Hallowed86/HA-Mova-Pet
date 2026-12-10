"""Private cache for MOVA profile images."""
from base64 import b64encode
from hashlib import sha256
from time import time
from urllib.parse import urlsplit

from aiohttp import ClientError, ClientTimeout
from homeassistant.helpers.storage import Store

AVATAR_HOST = "pet-oss-share-eu.iot.mova-tech.com"
MAX_BYTES = 512 * 1024
CHECK_INTERVAL = 24 * 60 * 60


def avatar_url(value):
    """Accept only the verified MOVA EU avatar host, without redirects."""
    if not isinstance(value, str) or len(value) > 4096:
        return None
    try:
        url = urlsplit(value)
    except ValueError:
        return None
    if url.scheme == "https" and url.netloc == AVATAR_HOST and url.path.startswith("/"):
        return value
    return None


def image_type(data):
    if data.startswith(b"\xff\xd8\xff") and data.endswith(b"\xff\xd9"):
        return "image/jpeg"
    if data.startswith(b"\x89PNG\r\n\x1a\n") and data.endswith(b"IEND\xaeB\x60\x82"):
        return "image/png"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP" and int.from_bytes(data[4:8], "little") + 8 == len(data):
        return "image/webp"
    return None


class AvatarCache:
    def __init__(self, hass, entry_id):
        self.store = Store(hass, 1, f"mova_pet.avatars.{entry_id}", private=True, atomic_writes=True)
        self.data = {}

    async def load(self):
        stored = await self.store.async_load()
        if isinstance(stored, dict):
            self.data = stored

    def get(self, identifier):
        return self.data.get(identifier, {}).get("image")

    async def refresh(self, session, references):
        """Check each photo at most daily and retain the prior copy on failure."""
        now = int(time())
        updated = dict(self.data)
        for identifier, reference in references.items():
            previous = updated.get(identifier, {})
            if now - previous.get("checked_at", 0) < CHECK_INTERVAL:
                continue
            if reference is None:
                if previous:
                    updated.pop(identifier)
                continue
            url = avatar_url(reference)
            if not url:
                continue
            entry = {**previous, "checked_at": now}
            result = await self._download(session, url, previous)
            if result is not None:
                entry.update(result)
            updated[identifier] = entry
        if updated != self.data:
            await self.store.async_save(updated)
            self.data = updated

    async def _download(self, session, url, previous):
        resource = sha256(urlsplit(url).path.encode()).hexdigest()
        headers = {"Accept": "image/jpeg, image/png, image/webp"}
        if resource == previous.get("resource") and previous.get("image") and previous.get("etag"):
            headers["If-None-Match"] = previous["etag"]
        try:
            async with session.get(url, headers=headers, allow_redirects=False,
                                   timeout=ClientTimeout(total=10)) as response:
                if response.status != 200 or response.content_type not in (
                    "image/jpeg", "image/png", "image/webp"
                ):
                    return None
                if response.content_length is not None and response.content_length > MAX_BYTES:
                    return None
                data = bytearray()
                async for chunk in response.content.iter_chunked(16384):
                    data.extend(chunk)
                    if len(data) > MAX_BYTES:
                        return None
                if image_type(data) != response.content_type:
                    return None
                digest = sha256(data).hexdigest()
                result = {"resource": resource, "digest": digest, "etag": response.headers.get("ETag")}
                if digest != previous.get("digest") or not previous.get("image"):
                    result["image"] = f"data:{response.content_type};base64,{b64encode(data).decode('ascii')}"
                return result
        except (ClientError, TimeoutError, ValueError):
            return None
