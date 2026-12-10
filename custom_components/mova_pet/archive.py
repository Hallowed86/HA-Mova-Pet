"""Local append-only research records; no media or account credentials."""
import asyncio
import json
from datetime import datetime, timedelta, timezone
from homeassistant.helpers.storage import Store

from .const import VISIT_BACKFILL_DAYS


def event_key(source, row):
    return source + ":" + json.dumps(row, sort_keys=True, ensure_ascii=True)


class ResearchArchive:
    def __init__(self, hass, entry_id):
        self.store = Store(hass, 1, f"mova_pet.research.{entry_id}", private=True)
        self.lock = asyncio.Lock()
        self.data = {}

    async def load(self):
        self.data = await self.store.async_load() or {}

    async def record(self, did, snapshot, extra=None, *, visit_pets=(), profiles=None):
        async with self.lock:
            device = self.data.setdefault(did, {"model": snapshot.get("model"), "events": {}, "changes": [], "last_properties": {}})
            changed = False
            now = datetime.now(timezone.utc).isoformat()
            if profiles is not None:
                device["profiles"] = profiles
                device["profiles_observed_at"] = now
                changed = True
            if visit_pets:
                links = device.setdefault("visit_pets", {})
                for row, identifier in visit_pets:
                    key = event_key("litter_daily", row)
                    if links.get(key) == identifier:
                        continue
                    if identifier is None:
                        links.pop(key, None)
                    else:
                        links[key] = identifier
                    changed = True
            def collect(source, rows):
                nonlocal changed
                for row in rows:
                    key = event_key(source, row)
                    if key not in device['events']:
                        device['events'][key] = {"source": source, "first_seen": now, "record": row}
                        changed = True
            for day in snapshot.get('days', {}).values():
                if day.get('api', {}).get('status') == 'ok':
                    collect('litter_daily', day.get('events', []))
            yesterday = snapshot.get("days", {}).get("yesterday", {})
            if yesterday.get("api", {}).get("status") == "ok" and not yesterday.get("page_full"):
                checked = device.setdefault("visit_days_checked", [])
                day = yesterday["date"]
                if day not in checked:
                    earliest = (datetime.fromisoformat(day).date() - timedelta(days=VISIT_BACKFILL_DAYS)).isoformat()
                    device["visit_days_checked"] = sorted({day, *(value for value in checked if value >= earliest)})
                    changed = True
            history = snapshot.get('feed_history', {})
            if history.get('status') == 'ok':
                collect('history_4.1', history.get('records', []))
            materials=snapshot.get('consumables',{})
            if materials.get('status')=='ok':
                collect('consumables',materials.get('records',[]))
            for key, value in (extra or {}).items():
                if not isinstance(value, dict):
                    continue
                if key.startswith('history_') and value.get('status') == 'ok':
                    collect(key, value.get('records', []))
                elif key.startswith('ref_'):
                    collect(key,[value])
                elif key in ('consumables','gallery_metadata') and value.get('status') == 'ok':
                    collect(key, value.get('records', []))
            for group in ('properties','litter_properties'):
                for key, row in snapshot.get(group, {}).items():
                    if row.get('code') != 0 or 'value' not in row:
                        continue
                    k = group + ':' + key
                    if k not in device['last_properties'] or device['last_properties'][k] != row['value']:
                        device['last_properties'][k] = row['value']
                        device['changes'].append({'observed_at':now,'property':k,'value':row['value']})
                        changed = True
            if changed:
                await self.store.async_save(self.data)

    async def backfill_visits(self, did, day, visits, earliest):
        """Merge visits and commit day coverage with the same archive write."""
        async with self.lock:
            device = self.data[did]
            events = dict(device["events"])
            links = dict(device.get("visit_pets", {}))
            by_time = {}
            for key, event in events.items():
                row = event["record"]
                if event["source"] != "litter_daily" or row.get("eventType") != 1:
                    continue
                try:
                    stamp = datetime.fromisoformat(row["timestamp"]).timestamp()
                except (KeyError, TypeError, ValueError):
                    continue
                by_time.setdefault(stamp, key)
            now = datetime.now(timezone.utc).isoformat()
            for row, identifier in visits:
                stamp = datetime.fromisoformat(row["timestamp"]).timestamp()
                key = by_time.get(stamp)
                if key is None:
                    key = event_key("litter_daily", row)
                    events[key] = {"source": "litter_daily", "first_seen": now, "record": row}
                    by_time[stamp] = key
                if identifier is not None:
                    links[key] = identifier
            checked = {stamp for stamp in device.get("visit_days_checked", []) if stamp >= earliest.isoformat()}
            checked.add(day.isoformat())
            updated = {**device, "events": events, "visit_pets": links, "visit_days_checked": sorted(checked)}
            await self.store.async_save({**self.data, did: updated})
            self.data[did] = updated

    def export(self, did):
        device = self.data.get(did, {})
        return {'events': list(device.get('events', {}).values()), 'property_changes': list(device.get('changes', [])), 'image_bytes': 0}
