"""Export a local support snapshot without activity or request logs."""

import json
import math
import re

from .device_profiles import profile

SAFE_TEXT = re.compile(r"[0-9|,:; .+\-]{1,160}\Z")


def _value_info(value):
    if type(value) is float and not math.isfinite(value):
        return {"type": "float"}
    if value is None or type(value) in (bool, int, float):
        return value
    if not isinstance(value, str):
        return {"type": type(value).__name__, "size": len(value) if isinstance(value, (list, dict)) else None}
    if not value:
        return ""
    try:
        parsed = json.loads(value)
    except (ValueError, RecursionError):
        parsed = None
    if isinstance(parsed, (dict, list)):
        return {"type": f"json_{type(parsed).__name__}", "size": len(parsed), "length": len(value)}
    if SAFE_TEXT.fullmatch(value) and re.search(r"[|,:;]", value) and not re.search(r"[0-9]{7,}", value):
        return value
    return {"type": "text", "length": len(value)}


def _device_snapshot(device):
    snapshot = {key: device[key] for key in ("model", "error", "days", "feed_history", "consumables") if key in device}
    if "pet_profiles" in device:
        snapshot["profile_count"] = len(device["pet_profiles"])
    if "visit_pets" in device:
        snapshot["visits_with_pet_id"] = sum(identifier is not None for _, identifier in device["visit_pets"])
    if "latest" in device:
        latest = device["latest"]
        snapshot["latest_visit"] = latest.isoformat() if latest else None
    for group in ("properties", "litter_properties"):
        if group not in device:
            continue
        properties = {}
        for key, row in device[group].items():
            item = {"code": row["code"]}
            if "value" in row:
                raw = row["value"]
                item["value"] = {"type": type(raw).__name__, "redacted": True} if key.startswith("1.") else _value_info(raw)
            properties[key] = item
        snapshot[group] = properties
    return snapshot


async def async_get_config_entry_diagnostics(hass, entry):
    """Report current integration health using the last in-memory snapshot."""
    coordinator = entry.runtime_data
    devices = []
    for device in (coordinator.data or {}).values():
        model = device["model"]
        capabilities = profile(model)
        devices.append({
            "model": model,
            "family": capabilities.family,
            "support": capabilities.verification,
            "camera_supported": capabilities.video,
            "status": "error" if "error" in device else (
                "unmapped" if capabilities.verification == "unmapped" else "available"
            ),
            "property_status": {
                key: row.get("code")
                for group in ("properties", "litter_properties")
                for key, row in device.get(group, {}).items()
            },
            "visit_query_status": {
                label: day.get("api", {}).get("status")
                for label, day in device.get("days", {}).items()
            },
        })
    return {"last_update_success": coordinator.last_update_success, "devices": devices}
