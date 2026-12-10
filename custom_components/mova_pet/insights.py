"""Local data and device associations for the cat and statistics views."""
from datetime import datetime, timedelta
from hashlib import sha256
from zoneinfo import ZoneInfo

import probatio
from homeassistant.components import websocket_api
from homeassistant.config_entries import ConfigEntryState
from homeassistant.helpers import entity_registry

from .device_profiles import profile as device_profile

from .bowl_meals import bowl_meals
from .const import CONF_LOCAL_CATS, DOMAIN, FEEDER, MODELS
from .weight import ambiguous_weight_records


def archive_days(devices, today, zone, period):
    """Summarize observed records by local day and device."""
    first = today - timedelta(days=period - 1)
    result = []
    for model, events in devices:
        days = {}
        ambiguous = ambiguous_weight_records(events)
        for event in events:
            row = event["record"]
            is_visit = event["source"] == "litter_daily" and row.get("eventType") == 1
            is_feed = event["source"] == "history_4.1" and model == "mova.feeder.q2503"
            if not (is_visit or is_feed):
                continue
            stamp = row.get("timestamp") if is_visit else row.get("create_time")
            if not stamp:
                continue
            try:
                when = datetime.fromisoformat(stamp)
            except (TypeError, ValueError):
                continue
            if when.tzinfo is None:
                continue
            day = when.astimezone(zone).date()
            if not first <= day <= today:
                continue
            summary = days.setdefault(day, {})
            if is_visit:
                for key in ("urine", "feces", "unclassified"):
                    summary.setdefault(key, 0)
                summary["visits"] = summary.get("visits", 0) + 1
                category = {1: "urine", 2: "feces"}.get(row.get("pissOrPoop"), "unclassified")
                summary[category] = summary.get(category, 0) + 1
                weight = row.get("weight_g") if id(row) not in ambiguous else None
                if type(weight) in (int, float) and weight > 0 and when > summary.get("_weight_time", datetime.min.replace(tzinfo=zone)):
                    summary.update(weight_g=weight, _weight_time=when)
            else:
                summary["feeds"] = summary.get("feeds", 0) + 1
                summary.setdefault("scheduled", 0)
                if any(arg.get("piid") == 1 and arg.get("value") == 1 for arg in row.get("args", [])):
                    summary["scheduled"] += 1
                portions = next((arg["value"] for arg in row.get("args", [])
                                 if arg.get("piid") == 4 and type(arg.get("value")) is int and arg["value"] >= 0), None)
                if portions is not None:
                    summary["portions"] = summary.get("portions", 0) + portions
        result.append({
            "name": MODELS.get(model, "MOVA Pet"),
            "family": "feeder" if model == "mova.feeder.q2503" else "litter",
            "days": [{"date": day.isoformat(), **{k: v for k, v in data.items() if not k.startswith("_")}}
                     for day, data in sorted(days.items())],
        })
    return result


def recent_activity(devices, zone):
    """Return the latest feed, visit and cleaning events already in the archive."""
    items = []
    for model, events in devices:
        for event in events:
            row = event["record"]
            source = event["source"]
            if source == "litter_daily" and row.get("eventType") in (1, 2):
                kind = "visit" if row["eventType"] == 1 else "cleaning"
                stamp = row.get("timestamp")
            elif source == "history_4.1" and model == "mova.feeder.q2503":
                kind = "feed"
                stamp = row.get("create_time")
            else:
                continue
            try:
                when = datetime.fromisoformat(stamp)
            except (TypeError, ValueError):
                continue
            if when.tzinfo is None:
                continue
            item = {"type": kind, "time": when.astimezone(zone).isoformat(), "device": MODELS[model]}
            if kind == "feed":
                args = {arg.get("piid"): arg.get("value") for arg in row.get("args", [])}
                item.update(portions=args.get(4), method=args.get(1))
            else:
                item.update({key: row.get(key) for key in ("pissOrPoop", "duration_ms", "weight_g", "operationType")})
            items.append(item)
    return sorted(items, key=lambda item: datetime.fromisoformat(item["time"]), reverse=True)[:12]


def _key(entry, kind, value):
    """Expose stable local keys in the UI instead of MOVA identifiers."""
    return sha256(f"{entry.entry_id}:{kind}:{value}".encode()).hexdigest()


def _profiles(entry):
    profiles = {}
    for snapshot in entry.runtime_data.archive.data.values():
        for profile in snapshot.get("profiles", []):
            profiles.setdefault(profile["id"], profile)
    return profiles


def _current_devices(entry):
    return {did: row["model"] for did, row in (entry.runtime_data.data or {}).items()
            if row.get("model") in MODELS}


def profile_insights(entry, today, zone, period):
    """Calculate statistics only for visits explicitly attributed by MOVA."""
    archive = entry.runtime_data.archive.data
    current = _current_devices(entry)
    manual = entry.options.get("device_links", {})
    results = []
    for identifier, profile in _profiles(entry).items():
        key = _key(entry, "pet", identifier)
        devices = []
        visits = []
        for did, model in current.items():
            snapshot = archive.get(did, {})
            device_key = _key(entry, "device", did)
            mova_linked = any(p["id"] == identifier and p["mova_linked"]
                              for p in snapshot.get("profiles", []))
            devices.append({"key": device_key, "name": MODELS[model], "mova_linked": mova_linked,
                            "manual": device_key in manual.get(key, [])})
        for snapshot in archive.values():
            model = snapshot.get("model")
            if model not in MODELS:
                continue
            events = snapshot.get("events", {})
            matched = [events[event_key] for event_key, owner in snapshot.get("visit_pets", {}).items()
                       if owner == identifier and event_key in events]
            if matched:
                ambiguous = ambiguous_weight_records(events.values())
                visits.append((model, [
                    {**event, "record": {**event["record"], "weight_g": None}}
                    if id(event["record"]) in ambiguous else event
                    for event in matched
                ]))
        results.append({
            "key": key, "name": profile["name"], "weight_g": profile["weight_g"],
            "profile": profile.get("fields", {}),
            "has_avatar": profile.get("has_avatar", False),
            "avatar": entry.runtime_data.avatars.get(identifier),
            "devices": devices, "history": archive_days(visits, today, zone, period),
            "today": archive_days(visits, today, zone, 1),
            "activity": recent_activity(visits, zone),
        })
    return results


@websocket_api.websocket_command({
    probatio.Required("type"): "mova_pet/insights",
    probatio.Required("period"): probatio.In((1, 7, 30, 365)),
})
@websocket_api.require_admin
@websocket_api.async_response
async def async_get_insights(hass, connection, msg):
    """Serve local profiles and archive summaries without requesting MOVA."""
    zone = ZoneInfo(hass.config.time_zone)
    entries = [entry for entry in hass.config_entries.async_entries(DOMAIN)
               if entry.state is ConfigEntryState.LOADED]
    cats = []
    local_names = []
    devices = []
    meals = []
    inventory = []
    known_empty_days = []
    registry = entity_registry.async_get(hass)
    today = datetime.now(zone).date()
    for entry in entries:
        cats.extend(profile_insights(entry, today, zone, msg["period"]))
        for did, device in (entry.runtime_data.data or {}).items():
            model = device["model"]
            capabilities = device_profile(model)
            inventory.append({
                "name": capabilities.name,
                "model": model,
                "family": capabilities.family,
                "support": capabilities.verification,
                "camera": registry.async_get_entity_id("camera", DOMAIN, f"{did}_live_video")
                          if capabilities.video else None,
                "metrics": {field: entity_id for field in capabilities.sensors
                            if (entity_id := registry.async_get_entity_id("sensor", DOMAIN, f"{did}_{field}"))},
            })
        local_names.extend(entry.options.get(CONF_LOCAL_CATS, "").splitlines())
        for did, snapshot in entry.runtime_data.archive.data.items():
            current = (entry.runtime_data.data or {}).get(did, {})
            model = snapshot.get("model") or current.get("model")
            if model in MODELS:
                devices.append((model, snapshot.get("events", {}).values()))
                known_empty_days.append([
                    day["date"] for day in current.get("days", {}).values()
                    if day.get("api", {}).get("status") == "ok" and not day.get("page_full")
                    and day.get("visit_count_first_page") == 0
                ])
            if model == FEEDER:
                windows = bowl_meals(snapshot.get("changes", []), zone,
                                     today - timedelta(days=msg["period"] - 1), today)
                if windows:
                    meals.append({"name": MODELS[model], "items": windows})
    known = {profile["name"].casefold() for profile in cats}
    for name in dict.fromkeys(name.strip() for name in local_names if name.strip()):
        if name.casefold() not in known:
            cats.append({"key": f"local:{name}", "name": name, "devices": [], "history": [], "today": [], "activity": []})
    summaries = archive_days(devices, today, zone, msg["period"])
    first = (today - timedelta(days=msg["period"] - 1)).isoformat()
    for summary, dates in zip(summaries, known_empty_days):
        existing = {day["date"] for day in summary["days"]}
        summary["days"].extend({"date": day, "visits": 0, "urine": 0, "feces": 0, "unclassified": 0}
                               for day in dates if first <= day <= today.isoformat() and day not in existing)
        summary["days"].sort(key=lambda day: day["date"])
    connection.send_result(msg["id"], {
        "date": today.isoformat(),
        "cats": cats,
        "devices": summaries,
        "activity": recent_activity(devices, zone),
        "meals": meals,
        "inventory": inventory,
    })


@websocket_api.websocket_command({
    probatio.Required("type"): "mova_pet/set_device_link",
    probatio.Required("pet"): str,
    probatio.Required("device"): str,
    probatio.Required("linked"): bool,
})
@websocket_api.require_admin
@websocket_api.async_response
async def async_set_device_link(hass, connection, msg):
    """Save an explicit local device link without changing the MOVA account."""
    pet, device = msg["pet"], msg["device"]
    for entry in hass.config_entries.async_entries(DOMAIN):
        if entry.state is not ConfigEntryState.LOADED:
            continue
        if not any(_key(entry, "pet", identifier) == pet for identifier in _profiles(entry)):
            continue
        if not any(_key(entry, "device", did) == device for did in _current_devices(entry)):
            break
        links = dict(entry.options.get("device_links", {}))
        assigned = set(links.get(pet, []))
        if msg["linked"]:
            assigned.add(device)
        else:
            assigned.discard(device)
        if assigned:
            links[pet] = sorted(assigned)
        else:
            links.pop(pet, None)
        hass.config_entries.async_update_entry(entry, options={**entry.options, "device_links": links})
        connection.send_result(msg["id"])
        return
    connection.send_error(msg["id"], "not_found", "MOVA Pet profile or device unavailable")
