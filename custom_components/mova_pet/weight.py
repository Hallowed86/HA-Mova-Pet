"""Experimental weight candidate, never mutate raw visits or counts."""
from datetime import datetime, timedelta
from math import isfinite

def estimate_latest(visits):
    rows = []
    for v in visits:
        w, d = v.get('weight_g'), v.get('duration_ms')
        if type(w) not in (int,float) or not isfinite(w) or not 0 < w < 20000:
            continue
        if type(d) not in (int,float) or not isfinite(d) or not 0 < d <= 3600000:
            continue
        try:
            start = datetime.fromisoformat(v['timestamp'])
            if start.tzinfo is None:
                continue
            end = start + timedelta(milliseconds=d)
        except (ValueError,TypeError,KeyError,OverflowError):
            continue
        rows.append((start,end,w,v.get('pissOrPoop')))
    rows.sort(reverse=True,key=lambda r:r[0])
    if not rows:
        return None
    a=rows[0]
    group=[r for r in rows if r[1]==a[1]]
    if len(group)==1:
        return {'weight_g':a[2],'method':'single_raw','source_count':1}
    if len(group)!=2:
        return None
    b=group[1]
    if a[3]!=0 or b[3]!=0 or not 0 < (a[0]-b[0]).total_seconds() <= 15:
        return None
    total=a[2]+b[2]
    # Require a prior classified, non-overlapping reading of similar total mass.
    ref=next((r for r in rows if r[1]<b[0] and r[3] in (1,2)
              and sum(x[1]==r[1] for x in rows)==1),None)
    if ref is None or not 0.85*ref[2] <= total <= 1.15*ref[2] or max(a[2],b[2]) >= .9*ref[2]:
        return None
    return {'weight_g':total,'method':'split_candidate','source_count':2}

def ambiguous_weight_records(events):
    """Exclude visits sharing an end time from normal weight charts."""
    endings = {}
    for event in events:
        if event["source"] != "litter_daily":
            continue
        row = event["record"]
        duration = row.get("duration_ms")
        if row.get("eventType") != 1 or type(duration) not in (int, float) or not 0 < duration <= 3600000:
            continue
        try:
            end = datetime.fromisoformat(row["timestamp"]) + timedelta(milliseconds=duration)
        except (ValueError, KeyError, TypeError, OverflowError):
            continue
        if end.tzinfo is not None:
            endings.setdefault(end, []).append(id(row))
    return {identifier for group in endings.values() if len(group) > 1 for identifier in group}


def liner_remaining(records):
    """Provisional mapping; never select an arbitrary ID if the candidates disagree."""
    vals={r.get('materialType'):r.get('remainDays') for r in records}
    a,b=vals.get(2),vals.get(3)
    return a if type(a) is int and type(b) is int and a==b and 0<=a<=365 else None
