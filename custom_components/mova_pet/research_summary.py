"""Research views assembled from the data already collected for diagnostics."""
from datetime import datetime, timedelta

from .bowl_meals import bowl_meals
from .const import FEEDER


def research_summary(snapshot, zone):
    archive = snapshot["research_archive"]
    events = archive["events"]
    if snapshot.get("model") == FEEDER:
        today = datetime.now(zone).date()
        photos = snapshot.get("extra_diagnostics", {}).get("gallery_metadata", {})
        latest_gallery = photos.get("records", [])
        feed_times = sorted({
            stamp for event in events if event["source"] == "history_4.1"
            and (stamp := _time(event["record"].get("create_time"))) is not None
        })
        candidates = []
        for image in latest_gallery:
            if not image.get("has_image_reference") or (when := _time(image.get("upload_time"))) is None:
                continue
            close = [stamp for stamp in feed_times if abs(when - stamp) <= timedelta(minutes=3)]
            if len(close) == 1:
                candidates.append({"upload_time": when.isoformat(), "feed_time": close[0].isoformat(),
                                   "difference_seconds": round((when - close[0]).total_seconds())})
        return {
            "bowl_meal_estimates": bowl_meals(archive["property_changes"], zone, today - timedelta(days=6), today),
            "gallery_metadata_status": photos.get("status", "not_available"),
            "gallery_records": len(latest_gallery),
            "possible_photo_matches_by_time": candidates,
        }
    return {
        "recent_cleaning_events": [
            event["record"] for event in reversed(events)
            if event["source"] == "litter_daily" and event["record"].get("eventType") == 2
        ][:20],
    }


def _time(value):
    try:
        stamp = datetime.fromisoformat(value)
    except (ValueError, TypeError):
        return None
    return stamp if stamp.tzinfo is not None else None
