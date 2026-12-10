"""Estimate completed meals from archived changes to a feeder bowl."""
from datetime import datetime, timedelta
from math import isfinite

from .const import BOWL_MISSING

EMPTY_TOLERANCE_G = 1
MAX_MEAL_DURATION = timedelta(hours=12)


def bowl_meals(changes, zone, first_day, last_day):
    """Report observed fill-to-empty cycles in the household's two meal windows."""
    samples = []
    for sample in changes:
        if sample.get("property") not in {"properties:2.2", "properties:2.4"}:
            continue
        try:
            when = datetime.fromisoformat(sample.get("observed_at"))
        except (TypeError, ValueError):
            continue
        if when.tzinfo is not None:
            samples.append((when.astimezone(zone), sample))
    samples.sort(key=lambda pair: pair[0])

    present = None
    empty_weight = None
    meal = None
    results = []
    for when, sample in samples:
        value = sample.get("value")
        if sample["property"] == "properties:2.2":
            present = (value & BOWL_MISSING) == 0 if type(value) is int and value >= 0 else None
            if present is not True:
                meal = None
                empty_weight = None
            continue
        if present is not True or type(value) not in (int, float) or not isfinite(value) or value < 0:
            continue
        if meal and when - meal["start"] > MAX_MEAL_DURATION:
            meal = None
        if value <= EMPTY_TOLERANCE_G:
            if meal and first_day <= meal["start"].date() <= last_day:
                results.append({
                    "start": meal["start"].isoformat(), "empty_at": when.isoformat(),
                    "window": meal["window"], "peak_g": meal["peak_g"],
                    "remaining_g": value,
                    "decrease_g": round(meal["peak_g"] - value, 1),
                })
            empty_weight = value
            meal = None
            continue
        if meal:
            meal["peak_g"] = max(meal["peak_g"], value)
            continue
        if empty_weight is None:
            continue
        empty_weight = None
        if 5 <= when.hour < 8 and 3 <= value <= 35:
            meal = {"start": when, "window": "morning", "peak_g": value}
        elif when.hour >= 17 and 45 <= value <= 250:
            meal = {"start": when, "window": "evening", "peak_g": value}
    return results
