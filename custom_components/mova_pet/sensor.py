"""Sensors for the verified feeder fields and litter box visits."""

from datetime import datetime
from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass
from homeassistant.const import UnitOfMass
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import BOWL_MISSING, DOMAIN, FEEDER, MODELS
from .device_profiles import profile
from .weight import estimate_latest, liner_remaining


async def async_setup_entry(hass, entry, async_add_entities):
    """Create sensors for the supported devices discovered at setup."""
    coordinator = entry.runtime_data
    entities = []
    for did, device in coordinator.data.items():
        fields = profile(device["model"]).sensors
        entities.extend(MovaSensor(coordinator, did, device["model"], field) for field in fields)
    async_add_entities(entities)


class MovaSensor(CoordinatorEntity, SensorEntity):
    """Represent one metric from a cloud snapshot."""

    _attr_has_entity_name = True

    def __init__(self, coordinator, did, model, field):
        super().__init__(coordinator)
        self.did = did
        self.field = field
        self._attr_translation_key = field
        icon = {"urine_today": "mdi:water", "feces_today": "mdi:emoticon-poop"}.get(field)
        if icon:
            self._attr_icon = icon
        self._attr_extra_state_attributes = {"mova_pet_metric": field}
        self._attr_unique_id = f"{did}_{field}"
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN, did)}, manufacturer="MOVA",
                                            model=MODELS[model], name=MODELS[model])
        if field == "estimated_weight":
            self._attr_entity_registry_enabled_default = False
        if field == "bowl_weight":
            self._attr_device_class = SensorDeviceClass.WEIGHT
            self._attr_native_unit_of_measurement = UnitOfMass.GRAMS
            self._attr_state_class = SensorStateClass.MEASUREMENT
        elif field in ("last_toilet_visit", "last_feed", "last_cleaning"):
            self._attr_device_class = SensorDeviceClass.TIMESTAMP
        elif field in ("raw_weight", "estimated_weight"):
            self._attr_device_class = SensorDeviceClass.WEIGHT
            self._attr_native_unit_of_measurement = UnitOfMass.GRAMS
        elif field == "liner_remaining":
            self._attr_native_unit_of_measurement = "d"
        elif field == "mean_visit_duration":
            self._attr_native_unit_of_measurement = "s"
        elif field == "cleaning_delay":
            self._attr_native_unit_of_measurement = "min"
        elif field == "bowl_status":
            self._attr_device_class = SensorDeviceClass.ENUM
            self._attr_options = ["missing", "present"]

    @property
    def available(self):
        """Mark individual devices unavailable on read errors."""
        device = self.coordinator.data.get(self.did, {})
        return super().available and bool(device) and "error" not in device

    @property
    def native_value(self):
        """Return the current value of this entity."""
        data = self.coordinator.data.get(self.did, {})
        if self.field == "liner_remaining":
            materials = data.get("consumables", {})
            return liner_remaining(materials.get("records", [])) if materials.get("status") == "ok" else None
        if self.field == "estimated_weight":
            days = data.get("days", {})
            if not days or any(d.get("api", {}).get("status") != "ok" or d.get("page_full") for d in days.values()):
                return None
            estimate = estimate_latest([v for d in days.values() for v in d.get("visits", [])])
            return estimate["weight_g"] if estimate else None
        if self.field == "last_toilet_visit":
            return data.get("latest")
        if self.field == "toilet_visits_today":
            today = data.get("days", {}).get("today", {})
            return None if today.get("page_full") else today.get("visit_count_first_page")

        if self.field in ("last_feed", "last_feed_portions", "last_feed_method", "last_feed_result"):
            history = data.get("feed_history", {})
            if history.get("status") != "ok":
                return None
            rows = []
            for row in history.get("records", []):
                args = {a["piid"]: a["value"] for a in row.get("args", [])}
                if type(args.get(2)) is int:
                    try:
                        rows.append((datetime.fromtimestamp(args[2], self.coordinator.client.zone), args))
                    except (ValueError, OverflowError, OSError):
                        pass
            if not rows:
                return None
            when, args = max(rows, key=lambda x:x[0])
            return {"last_feed":when, "last_feed_portions":args.get(4), "last_feed_method":{0:"button",1:"scheduled",3:"automatic_refill",4:"app_manual"}.get(args.get(1),"unknown"), "last_feed_result":{1:"success",2:"failed"}.get(args.get(6),"unknown")}[self.field]
        if self.field == "cleaning_delay":
            return data.get("litter_properties", {}).get("3.11", {}).get("value")
        if self.field in ("toilet_visits_yesterday", "urine_today", "feces_today", "unknown_today", "mean_visit_duration", "last_cleaning", "raw_weight", "waste_bin_report"):
            days = data.get("days", {})
            today = days.get("today", {})
            if self.field == "toilet_visits_yesterday":
                day = days.get("yesterday", {})
                return day.get("visit_count_first_page") if not day.get("page_full") else None
            if self.field in ("urine_today", "feces_today", "unknown_today", "mean_visit_duration"):
                if today.get("api", {}).get("status") != "ok" or today.get("page_full"):
                    return None
                visits = today.get("visits", [])
                if self.field == "mean_visit_duration":
                    durations = [v["duration_ms"] for v in visits if type(v.get("duration_ms")) in (int,float)]
                    return round(sum(durations)/len(durations)/1000,1) if durations else None
                if self.field == "unknown_today":
                    return sum(v.get("pissOrPoop") not in (1, 2) for v in visits)
                code = {"urine_today":1,"feces_today":2}[self.field]
                return sum(v.get("pissOrPoop") == code for v in visits)
            if any(d.get("api", {}).get("status") != "ok" or d.get("page_full") for d in days.values()) or not days:
                return None
            events = sorted((v for d in days.values() for v in d.get("events",[]) if v.get("timestamp")),key=lambda v:v["timestamp"],reverse=True)
            if self.field == "last_cleaning":
                return next((datetime.fromisoformat(v["timestamp"]) for v in events if v.get("eventType")==2),None)
            if self.field == "raw_weight":
                return next((v.get("weight_g") for v in events if v.get("eventType")==1),None)
            return next(({7:"full",8:"cleared"}[v["eventType"]] for v in events if v.get("eventType") in (7,8)),None)

        properties = data.get("properties", {})
        if self.field == "readable_properties":
            return sum("value" in row for row in properties.values()) if properties else None
        flags = properties.get("2.2", {}).get("value")
        if type(flags) is not int or flags < 0:
            return None
        missing = bool(flags & BOWL_MISSING)
        if self.field == "bowl_status":
            return "missing" if missing else "present"
        weight = properties.get("2.4", {}).get("value")
        return weight if not missing and type(weight) in (int, float) and 0 <= weight < float("inf") else None
