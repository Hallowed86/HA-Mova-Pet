"""Authenticated read-only client for MOVA's EU cloud."""

from __future__ import annotations

import asyncio
import base64
from contextvars import ContextVar
from functools import wraps
from datetime import datetime, timedelta
import hashlib
import json
import re
from urllib.parse import quote
import math
import time
from zoneinfo import ZoneInfo

from aiohttp import ClientError, ClientSession, ClientTimeout

from .const import DEFAULT_REGION, FEEDER, LITTERBOX, MODELS, PRIME, SERVERS
from .device_profiles import profile
from .reference_api import ROUTES, PROBES, PET_REQUIRED
from .profiles import parse_profiles, pet_id

# Request formats documented in knowald/ha-mova-litterbox, docs/api-reference.md.
# Feeder properties were verified with the q2503 device in the MOVA EU cloud.
APP_AUTH = base64.b64encode(b"mova_app:V7KoChLW8vHACqGb").decode("ascii")
PASSWORD_SALT = "RAylYC%fmSKp7%Tq"
SIGNING_SALT = "gigxlmqwZ]7oWZUF"
LOGIN_PATH = "/dreame-auth/oauth/token"
DEVICES_PATH = "/dreame-user-iot/iotuserbind/device/listV4"
PROPERTIES_PATH = "/dreame-iot-com-20000/device/sendCommand"
HISTORY_PATH = "/dreame-user-iot/iotstatus/history"
PET_PATH = "/mova/mova-pet/mova-pet-cat-litter"
VISITS_PATH = "/mova/mova-pet/mova-pet-cat-litter/visitToilet/detail"


class MovaError(Exception):
    """Sanitized MOVA response error."""


class MovaBackoff(MovaError):
    """Cloud cooldown; stop current batch."""


class MovaAuthError(MovaError):
    """Authentication failed."""


def _digest(value: str) -> str:
    return hashlib.md5(value.encode(), usedforsecurity=False).hexdigest()


def _api_message(data: dict) -> str:
    code = data.get("code")
    return f" (API code {code})" if type(code) is int else ""


def _visit_time(value, zone: ZoneInfo) -> datetime | None:
    try:
        if type(value) in (int, float) or isinstance(value, str) and value.isdecimal():
            seconds = float(value)
            return datetime.fromtimestamp(seconds / 1000 if seconds >= 10**12 else seconds, zone)
        if isinstance(value, str):
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return parsed.astimezone(zone) if parsed.tzinfo else parsed.replace(tzinfo=zone)
    except (ValueError, OverflowError, OSError):
        pass
    return None


def _numeric_fields(value, keys):
    if not isinstance(value, dict):
        return {}
    return {k: value[k] for k in keys if k in value and type(value[k]) in (int,float) and math.isfinite(value[k])}


def _shape(value, depth=0):
    if depth >= 3:
        return type(value).__name__
    if isinstance(value, dict):
        # Never reveal unknown keys that could be identifiers.
        allowed = {"code","data","success","msg","message","list","records","page","total","toiletDetailInfoRespList","history","createTime","eventType","operationType","pissOrPoop","weight","timeDuration","startTimestamp","piid","value","toiletsCount","durationAvg","toiletDifferenceCount","materialType","remainDays","currentCountList","yesterdayCountList"}
        return {"fields":{k:_shape(v,depth+1) for k,v in value.items() if k in allowed},"other_fields":sum(k not in allowed for k in value)}
    if isinstance(value,list):
        return {"count":len(value),"sample":_shape(value[0],depth+1) if value else None}
    return type(value).__name__


def _meta(data):
    code = data.get("code")
    return {"code":code if type(code) is int else None,"success":data.get("success") if type(data.get("success")) is bool else None,"shape":_shape(data)}


def _records(data, keys):
    meta = _meta(data)
    payload = data.get("data",data)
    if meta["success"] is False or meta["code"] not in (None,0,200):
        return [], {**meta,"status":"api_error"}
    if isinstance(payload,list):
        return payload,{**meta,"status":"ok","list_field":"data"}
    if isinstance(payload,dict):
        for key in keys:
            if isinstance(payload.get(key),list):
                return payload[key],{**meta,"status":"ok","list_field":key}
    return [],{**meta,"status":"unexpected_shape"}


def _safe_visit(row, zone):
    result = _numeric_fields(row,("eventType","operationType","pissOrPoop","weight","timeDuration"))
    for key in ("eventType","operationType","pissOrPoop"):
        v = row.get(key)
        if isinstance(v,str) and v.isdecimal() and len(v)<=3:
            result[key] = int(v)
    when = _visit_time(row.get("startTimestamp"),zone)
    result.update(timestamp=when.isoformat() if when else None,weight_g=result.get("weight"),duration_ms=result.get("timeDuration"))
    return result


def _safe_history(row, zone):
    raw = row.get("history")
    try:
        args = json.loads(raw) if isinstance(raw,str) else raw
    except (ValueError,RecursionError):
        args = None
    result = {"shape":_shape(row),"args":[]}
    when = _visit_time(row.get("createTime"),zone)
    result["create_time"] = when.isoformat() if when else None
    if isinstance(args,list):
        for item in args[:50]:
            if isinstance(item,dict) and type(item.get("piid")) is int:
                value = item.get("value")
                result["args"].append({"piid":item["piid"],"value":value if type(value) in (bool,int,float) and math.isfinite(value) else {"type":type(value).__name__}})
    return result


_REQUEST_SOURCE = ContextVar("mova_request_source", default="poll")


def request_source(source):
    def decorate(method):
        @wraps(method)
        async def wrapped(*args, **kwargs):
            token = _REQUEST_SOURCE.set(source)
            try:
                return await method(*args, **kwargs)
            finally:
                _REQUEST_SOURCE.reset(token)
        return wrapped
    return decorate


class CloudClient:
    """Use a single MOVA cloud session for owned pet devices."""

    def __init__(self, session: ClientSession, email: str, password: str, zone: str, region: str = DEFAULT_REGION) -> None:
        self.region = region
        self.base_url, self.country = SERVERS[region]
        self.session = session
        self.email = email
        self.password = password
        self.zone = ZoneInfo(zone)
        self.token = ""
        self.token_until = 0.0
        self.uid = None
        self._domains = {}
        self._inventory = None
        self._inventory_until = 0
        self._capabilities = {}
        self._video_cache = {}
        self._video_token = None
        self._video_token_until = 0.0
        self._cache = {}
        self._lock = asyncio.Lock()
        self.batch_lock = asyncio.Lock()
        self._next_request = 0.0
        self._blocked_until = 0.0
        self._auth_blocked = False
        self.request_counts = {"attempted":0,"http_ok":0,"http_error":0,"network_error":0,"cooldown_rejections":0,"auth_rejections":0}
        self.requests_by_route = {}
        self.save_probe_cursor = None
        self.camera_counts = {"start_attempts":0,"sessions_started":0,"stop_attempts":0,"stop_returned":0,"stop_errors":0}
        self._probe_cursor = {}
        self._profile_refresh_after = {}
        self.unknown_models = []

    async def _request(self, method, path, stage, **kwargs):
        route = f"{method} {path.partition('?')[0]}"
        counts = self.requests_by_route.setdefault(_REQUEST_SOURCE.get(), {}).setdefault(
            route, dict.fromkeys((*self.request_counts, "api_ok", "api_error", "api_unclassified"), 0)
        )
        async with self._lock:
            if self._auth_blocked:
                self.request_counts["auth_rejections"] += 1
                counts["auth_rejections"] += 1
                raise MovaAuthError("Authentication paused until reload or reauth")
            if time.monotonic() < self._blocked_until:
                self.request_counts["cooldown_rejections"] += 1
                counts["cooldown_rejections"] += 1
                raise MovaBackoff("Cloud cooldown active")
            await asyncio.sleep(max(0, self._next_request-time.monotonic()))
            self.request_counts["attempted"] += 1
            counts["attempted"] += 1
            try:
                async with self.session.request(method, self.base_url + path, timeout=ClientTimeout(total=12), allow_redirects=False, **kwargs) as response:
                    outcome = "http_ok" if response.status == 200 else "http_error"
                    self.request_counts[outcome] += 1
                    counts[outcome] += 1
                    if response.status in (401,403) or (stage == "Login" and response.status == 400):
                        self._auth_blocked = True
                        raise MovaAuthError(f"{stage}: HTTP {response.status}")
                    if response.status == 429 or response.status >= 500:
                        retry = response.headers.get("Retry-After", "")
                        self._blocked_until = time.monotonic()+max(900, int(retry) if retry.isdecimal() and len(retry)<10 else 0)
                        raise MovaBackoff(f"{stage}: HTTP {response.status}; cooldown")
                    if response.status != 200:
                        raise MovaError(f"{stage}: HTTP {response.status}")
                    data = await response.json(content_type=None)
                    if not isinstance(data, dict):
                        counts["api_unclassified"] += 1
                    elif stage == "Login":
                        valid_token = isinstance(data.get("access_token"), str) and bool(data["access_token"])
                        outcome = "api_ok" if valid_token and data.get("region") in (None, self.region) else "api_error"
                        counts[outcome] += 1
                    else:
                        code, success = data.get("code"), data.get("success")
                        if success is False or (type(code) is int and code not in (0, 200)):
                            counts["api_error"] += 1
                        elif success is True or (type(code) is int and code in (0, 200)):
                            counts["api_ok"] += 1
                        else:
                            counts["api_unclassified"] += 1
                    if isinstance(data, dict) and data.get("code") in (401,403,429):
                        if data["code"] in (401,403):
                            self._auth_blocked = True
                            raise MovaAuthError("API authentication rejected")
                        self._blocked_until = time.monotonic()+900
                        raise MovaBackoff("API rate limit")
            except (ClientError, TimeoutError, ValueError):
                self.request_counts["network_error"] += 1
                counts["network_error"] += 1
                self._blocked_until = time.monotonic()+300
                raise MovaBackoff(f"{stage}: connection or format error; cooldown") from None
            finally:
                self._next_request = time.monotonic()+1.5
            if not isinstance(data, dict):
                raise MovaError(f"{stage}: unexpected response")
            return data

    async def cached(self, key, ttl, fn):
        old = self._cache.get(key)
        if old and time.monotonic()-old[0] < ttl:
            return old[1]
        value = await fn()
        if not isinstance(value, dict) or value.get("status") not in ("api_error", "unexpected_shape", "error", "paused"):
            self._cache[key] = (time.monotonic(), value)
        return value

    async def _post(self, path: str, stage: str, *, form=None, body=None, auth=True) -> dict:
        headers = {"Authorization": f"Basic {APP_AUTH}", "Tenant-Id": "000002",
                   "Accept": "application/json"}
        if auth:
            headers["Dreame-Auth"] = self.token
        return await self._request("POST", path, stage, headers=headers, data=form, json=body)

    async def _login(self) -> None:
        data = await self._post(LOGIN_PATH, "Login", auth=False, form={
            "grant_type": "password", "scope": "all", "platform": "ANDROID",
            "type": "account", "username": self.email,
            "password": _digest(self.password + PASSWORD_SALT), "country": self.country, "lang": "en",
        })
        token = data.get("access_token")
        if not isinstance(token, str) or not token:
            raise MovaAuthError("Login: no access token")
        if data.get("region") not in (None, self.region):
            raise MovaAuthError("Login: account region does not match the selected server")
        ttl = data.get("expires_in")
        ttl = min(ttl, 3600) if type(ttl) is int and ttl > 0 else 1800
        self.token_until = time.monotonic() + max(1, ttl - 30)
        self.token = token
        self.uid = data.get("uid")

    async def _read(self, path: str, stage: str, body: dict) -> dict:
        try:
            return await self._post(path, stage, body=body)
        except (MovaAuthError, MovaBackoff):
            self.token_until = 0
            raise

    async def devices(self) -> dict[str, str]:
        if time.monotonic() >= self.token_until:
            await self._login()
        if self._inventory is not None and time.monotonic() < self._inventory_until:
            return self._inventory
        body = {"current": 1, "size": 200, "lang": "en", "sharedStatus": 1,
                "timestamp": int(time.time() * 1000)}
        values = "&".join(f"{key}={value}" for key, value in sorted(body.items()))
        body["sign"] = _digest(values + SIGNING_SALT)
        data = await self._read(DEVICES_PATH, "Device list", body)
        try:
            records = data["data"]["page"]["records"]
        except (KeyError, TypeError):
            raise MovaError("Device list: missing records" + _api_message(data)) from None
        if not isinstance(records, list):
            raise MovaError("Device list: unexpected records")
        self._domains = {str(r["did"]): r["bindDomain"].split(".")[0] for r in records if isinstance(r, dict) and r.get("did") and isinstance(r.get("bindDomain"), str) and re.fullmatch(r"[0-9]+(?:\.[A-Za-z0-9.-]+)?", r["bindDomain"])}
        self._capabilities = {str(r["did"]): {"video_markers": sorted({marker for marker in ("video_tx", "video_ali", "video_agora", "STREAM_TX", "STREAM_ALI", "STREAM_AGORA") if marker.lower() in json.dumps(r, ensure_ascii=False).lower()})} for r in records if isinstance(r,dict) and r.get("did")}
        for record in records:
            if not isinstance(record, dict) or not record.get("did"):
                continue
            info = record.get("deviceInfo")
            if isinstance(info, dict):
                vendors = info.get("defaultVendors")
                self._capabilities[str(record["did"])]["default_vendors"] = [v for v in vendors if v in ("tx","ali","agora")] if isinstance(vendors,list) else []
                self._capabilities[str(record["did"])]["dynamic_vendor"] = info.get("videoDynamicVendor") is True
        self.unknown_models = sorted({r["model"] for r in records if isinstance(r,dict) and isinstance(r.get("model"),str) and re.fullmatch(r"mova\.(?:litterbox|feeder|fountain|waterer)\.[A-Za-z0-9_-]{1,40}",r["model"]) and r["model"] not in MODELS})
        self._inventory = {
            str(record["did"]): record["model"]
            for record in records
            if isinstance(record, dict) and isinstance(record.get("model"), str)
            and profile(record["model"]).family != "unknown" and record.get("did")
        }

        self._inventory_until = time.monotonic()+1800
        return self._inventory

    @request_source("camera")
    async def video_credentials(self, did):
        """Provision one owned q2503 camera, using the shared cloud throttle."""
        async with self.batch_lock:
            if self._auth_blocked:
                raise MovaAuthError("Authentication paused")
            if time.monotonic() < self._blocked_until:
                raise MovaBackoff("Cloud cooldown active")
            cached = self._video_cache.get(did)
            if cached and time.monotonic() < cached[0]:
                return dict(cached[1])
            if not profile((await self.devices()).get(did)).video:
                raise MovaError("Camera: unsupported device")
            async def call(endpoint, body):
                body = dict(body, timestamp=int(time.time()*1000))
                body["sign"] = _digest("&".join(f"{k}={v}" for k,v in sorted(body.items()))+SIGNING_SALT)
                result = await self._read("/dreame-third-video/tx/"+endpoint, "Camera provisioning", body)
                if result.get("code") != 0 or result.get("success") is not True:
                    raise MovaError("Camera provisioning rejected")
                data = result.get("data", {})
                data = data.get("data") if isinstance(data, dict) else None
                if not isinstance(data, dict):
                    raise MovaError("Camera provisioning: unexpected response")
                return data
            if not self._video_token or time.monotonic() >= self._video_token_until:
                video = await call("user/accesstoken", {"os":"android"})
                token = video.get("token")
                if not isinstance(token, str) or not token:
                    raise MovaError("Camera: missing video token")
                expire = video.get("expireAt")
                if type(expire) is int:
                    epoch = expire / 1000 if expire > 10**12 else expire
                    ttl = max(0, min(600, epoch-time.time()-30))
                else:
                    ttl = 0
                self._video_token = token
                self._video_token_until = time.monotonic()+ttl
            access = self._video_token
            role = await call("dev/isDevUser", {"accesstoken":access,"did":did})
            if role.get("isDevUser") is not True:
                raise MovaError("Camera permission not confirmed")
            identity = await call("mgr/dev/getIdentity", {"did":did,"os":"android"})
            p2p = await call("dev/getP2PInfo", {"accesstoken":access,"did":did})
            fields = {"channel_id":identity.get("deviceId"), "product_id":identity.get("productId"), "device_name":identity.get("deviceName"), "secret_id":identity.get("secretId"), "secret_key":identity.get("secretKey"), "p2p_info":p2p.get("p2pInfo"), "stream_channel":0}
            if any(not isinstance(v,str) or not v for k,v in fields.items() if k != "stream_channel") or not fields["p2p_info"].startswith("XP2P"):
                raise MovaError("Camera: incomplete XP2P identity")
            self._video_cache[did] = (min(time.monotonic()+300,self._video_token_until), fields)
            return dict(fields)

    async def _feeder_properties(self, did: str, services, props) -> dict:
        readings = {}
        for service in services:
            body = {"did": did, "id": service, "timestamp": int(time.time() * 1000),
                    "data": {"did": did, "from": "", "id": service, "method": "get_properties",
                             "params": [{"did": did, "siid": service, "piid": prop}
                                        for prop in props]}}
            path = f"/dreame-iot-com-{self._domains.get(did, '20000')}/device/sendCommand"
            data = await self._read(path, f"Property service {service}", body)
            payload = data.get("data", data)
            results = payload.get("result") if isinstance(payload, dict) else None
            if not isinstance(results, list):
                raise MovaError(f"Feeder service {service}: missing results" + _api_message(data))
            for item in results:
                if not isinstance(item, dict) or item.get("siid") != service:
                    continue
                prop = item.get("piid")
                if type(prop) is not int or prop not in props:
                    continue
                code = item.get("code")
                row = {"code": code if type(code) is int else None}
                if code == 0 and "value" in item:
                    row["value"] = item["value"]
                readings[f"{service}.{prop}"] = row
        return readings

    async def feeder(self, did: str) -> dict:
        # q2503: supported keys observed in the two v0.1.2 exports.
        keys = {1: (4, 5), 2: (1, 2, 3, 4, 5, 6, 10),
                3: tuple(range(1, 17)), 6: (2, 3)}
        return await self.read_groups(did, keys)

    async def read_groups(self, did, keys):
        result = {}
        for service, props in keys.items():
            for i in range(0, len(props), 8):
                try:
                    result.update(await self._feeder_properties(did, (service,), props[i:i+8]))
                except (MovaAuthError, MovaBackoff):
                    raise
                except MovaError:
                    for prop in props[i:i+8]:
                        result[f"{service}.{prop}"] = {"code": None}
        return result

    async def feeder_probe(self, did):
        return await self.feeder(did)

    async def _get(self, path, params):
        headers = {"Authorization": f"Basic {APP_AUTH}", "Tenant-Id": "000002",
                   "Dreame-Auth": self.token, "Accept": "application/json"}
        return await self._request("GET", path, "Summary", headers=headers, params=params)

    async def event_history(self, did, siid, eiid):
        request = {"from": 1, "limit": 50, "siid": str(siid), "eiid": str(eiid), "region": self.region, "type": 3}
        data = await self._read(HISTORY_PATH, "Event history", {**request, "did": did, "uid": str(self.uid)})
        records, meta = _records(data, ("list", "records"))
        return {**meta, "request": request, "records": [_safe_history(r, self.zone) for r in records if isinstance(r, dict)]}

    def _visit_request(self, did, day, page=1):
        if not self.uid:
            raise MovaError("Litter box: account ID missing")
        return {"all": True, "date": day.strftime("%Y/%m/%d"), "did": did,
                "filterType": 0, "pageNo": page, "pageSize": 50, "petId": "",
                "uid": str(self.uid), "unknown": False, "zone": self.zone.key,
                "timestamp": int(time.time() * 1000)}

    @request_source("visit_backfill")
    async def historical_visits(self, did, day):
        """Read a complete historical day or leave it pending on an incomplete response."""
        async with self.batch_lock:
            model = (await self.devices()).get(did)
            if model not in (LITTERBOX, PRIME):
                raise MovaError("History: unsupported litter box")
            visits = {}
            seen_pages = set()
            for page in range(1, 11):
                body = self._visit_request(did, day, page)
                data = await self._read(VISITS_PATH, "Historical litter box visits", body)
                entries, meta = _records(data, ("toiletDetailInfoRespList", "records", "list"))
                if meta["status"] != "ok":
                    raise MovaError("History: no usable visit list")
                page_times = []
                for row in entries:
                    if not isinstance(row, dict):
                        raise MovaError("History: invalid event")
                    event = _safe_visit(row, self.zone)
                    when = _visit_time(event["timestamp"], self.zone)
                    if when is None or when.date() != day:
                        raise MovaError("History: event outside requested day")
                    stamp = when.timestamp()
                    page_times.append((stamp, event.get("eventType")))
                    if event.get("eventType") == 1:
                        identifier = pet_id(row.get("petId"))
                        if stamp not in visits or identifier is not None:
                            visits[stamp] = (event, identifier)
                if len(entries) < body["pageSize"]:
                    return list(visits.values())
                signature = tuple(page_times)
                if signature in seen_pages:
                    raise MovaError("History: repeated page")
                seen_pages.add(signature)
            raise MovaError("History: pagination limit reached")

    async def litterbox(self, did: str) -> dict:
        today = datetime.now(self.zone).date()
        days = {}
        latest = None
        visit_pets = []
        for label, day in (("today", today), ("yesterday", today - timedelta(days=1))):
            body = self._visit_request(did, day)
            request = {k:v for k,v in body.items() if k not in ("did", "uid", "petId")}
            try:
                data = await self._read(VISITS_PATH, "Litter box visits", body)
                entries, meta = _records(data, ("toiletDetailInfoRespList", "records", "list"))
            except (MovaAuthError, MovaBackoff):
                raise
            except MovaError as error:
                entries, meta = [], {"status": "error", "error": str(error)}
            events = []
            for row in entries:
                if not isinstance(row, dict):
                    continue
                event = _safe_visit(row, self.zone)
                events.append(event)
                if event.get("eventType") == 1 and event.get("timestamp"):
                    visit_pets.append((event, pet_id(row.get("petId"))))
            visits = [r for r in events if r.get("eventType") in (1, "1")]
            for visit in visits:
                when = _visit_time(visit.get("timestamp"), self.zone)
                if when and (latest is None or when > latest):
                    latest = when
            types = {}
            for event in events:
                key = str(event.get("eventType", "unknown"))
                types[key] = types.get(key, 0) + 1
            days[label] = {"date": day.isoformat(), "visits": visits, "events": events,
                           "detail_count": len(entries), "event_types": types,
                           "visit_count_first_page": len(visits) if meta["status"] == "ok" else None,
                           "page_full": len(entries) >= 50, "api": meta, "request": request}
        return {"days": days, "latest": latest, "visit_pets": visit_pets}

    async def consumables(self,did):
        body={"did":did,"uid":str(self.uid),"timestamp":int(time.time()*1000)}
        data=await self._read(PET_PATH+"/consumeMaterial/getMaterialRemainDays?did="+quote(did,safe=""),"Consumables",body)
        records,meta=_records(data,("list","records"))
        return {**meta,"records":[_numeric_fields(r,("materialType","remainDays")) for r in records if isinstance(r,dict)]}

    async def reference_read(self,did,model,operation,payload=None):
        """Internal allowlisted research reads, sanitized response only. No HA write service."""
        route=ROUTES.get(operation)
        if route is None or not route.read_only or model not in (LITTERBOX,PRIME) or (await self.devices()).get(did)!=model:
            raise MovaError("Reference operation not permitted")
        supplied=dict(payload or {})
        if operation in PET_REQUIRED and not supplied.get("petId"):
            raise MovaError("Pet ID required")
        if operation=="get_visit" and not supplied:
            raise MovaError("Visit selector required")
        params={**supplied,"did":did,"model":model,"uid":str(self.uid),"timestamp":int(time.time()*1000)}
        if operation=="get_pets":
            params.setdefault("deviceFlag",1)
        if operation in ("get_current_visits","get_visits","get_device_abnormal_visits","get_health_records"):
            params.setdefault("date",datetime.now(self.zone).strftime("%Y/%m/%d"))
            params.setdefault("zone",self.zone.key)
        if operation=="get_visits":
            params.update(all=True,unknown=False,pageNo=1,pageSize=50,filterType=0)
        path=route.path
        if operation=="get_consumables":
            path += "?did="+quote(did,safe="")
        data=await (self._get(path,params) if route.method=="GET" else self._read(path,"Reference "+operation,params))
        meta = _meta(data)
        result = {**meta, "status": "ok" if meta["code"] in (0, 200) and meta["success"] is not False
                  else "api_error", "experimental": True}
        if result["status"] == "ok" and operation in ("get_pet_devices", "get_pet_device_relations"):
            payload = data.get("data")
            if isinstance(payload, list):
                result["record_count"] = len(payload)
            elif isinstance(payload, dict):
                result["list_counts"] = {
                    key: len(value) for key, value in payload.items()
                    if key in {"list", "records", "deviceList", "devices", "relations", "petDeviceList"}
                    and isinstance(value, list)
                }
        return result

    @request_source("diagnostics")
    async def extra_diagnostics(self, did, model):
        # Expensive exploratory calls only on diagnostic download, not HA startup.
        if profile(model).verification == "unmapped":
            return {"status": "unmapped"}
        out = {}
        async def capture(key, fn):
            try:
                out[key] = await fn()
            except (MovaAuthError, MovaBackoff):
                raise
            except MovaError as error:
                out[key] = {"status": "error", "error": str(error)}
        if model == FEEDER:
            # Unverified event IDs; numeric arguments only, no meaning inferred.
            for siid, eiid in ((2,1),(2,2),(3,1),(3,2),(4,1),(4,2),(6,1)):
                if (siid, eiid) == (4,1):
                    await capture("history_4.1", lambda: self.cached((did,"feed_history"),300,lambda: self.event_history(did,4,1)))
                else:
                    await capture(f"history_{siid}.{eiid}", lambda s=siid,e=eiid: self.cached((did,"research_history",s,e),1800,lambda: self.event_history(did,s,e)))
            out["camera_capabilities"] = self._capabilities.get(did,{})
            out["snapshot_status"] = "xp2p_on_demand_experimental"
            # Documented mower gallery route; q2503 compatibility/signature unverified.
            # Read metadata only; never fetch or export signed URLs or images.
            async def gallery():
                body = {"did":did,"timestamp":int(time.time()*1000)}
                body["sign"] = _digest("&".join(f"{k}={v}" for k,v in sorted(body.items()))+SIGNING_SALT)
                data = await self._read("/dreame-user-iot/iotoss/userDidOssList?current=1&size=10", "Gallery metadata", body)
                records, meta = _records(data,("records","list"))
                if meta["status"] == "unexpected_shape" and isinstance(data.get("records"),list):
                    records,meta = data["records"],{**meta,"status":"ok","list_field":"records"}
                return {**meta,"experimental":True,"records":[{**_numeric_fields(r,("fileSize","category")),"type":r.get("type") if r.get("type") in ("jpg","thumb","mp4","png") else "unknown","upload_time": t.isoformat() if (t:=_visit_time(r.get("uploadTime"),self.zone)) else None,"has_image_reference":bool(r.get("filepath")),"has_video_reference":bool(r.get("videoPath"))} for r in records[:10] if isinstance(r,dict)]}
            await capture("gallery_metadata", gallery)
        else:
            await capture("history_4.1", lambda: self.event_history(did,4,1))
            for offset in (0,1):
                day = datetime.now(self.zone).date() - timedelta(days=offset)
                async def summary(day=day):
                    data = await self._get(PET_PATH+"/visitToilet/currentInfo", {"date":day.strftime("%Y/%m/%d"), "zone":self.zone.key,"did":did,"uid":str(self.uid)})
                    payload = data.get("data",data)
                    return {"date":day.isoformat(), "api":_meta(data), "values":_numeric_fields(payload, ("toiletsCount","durationAvg","toiletDifferenceCount"))}
                await capture(f"summary_{offset}", summary)
            await capture("consumables", lambda: self.cached((did,"consumables"),21600,lambda: self.consumables(did)))
            await capture("litter_properties", lambda: self.read_groups(did,{2:(1,2,5,10),3:tuple(range(9,18))} if model==LITTERBOX else {1:(4,5),2:(1,2,5,6,10,11),3:(1,2,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21)}))
            # At most three new read probes per uncached manual diagnostic.
            cursor = self._probe_cursor.get(did,0)
            for i in range(3):
                operation=PROBES[(cursor+i)%len(PROBES)]
                try:
                    await capture("ref_"+operation,lambda op=operation:self.reference_read(did,model,op))
                except (MovaAuthError, MovaBackoff) as error:
                    out["research_pause"] = {"status": "paused", "operation": operation, "error": str(error)}
                    break
                self._probe_cursor[did] = (cursor + i + 1) % len(PROBES)
                if self.save_probe_cursor:
                    await self.save_probe_cursor(dict(self._probe_cursor))
        if "research_pause" in out:
            out["status"] = "paused"
        return out

    async def _refresh_profiles(self, did, model):
        """Refresh once per six hours per device, retry failures after 30 minutes."""
        if time.monotonic() < self._profile_refresh_after.get(did, 0):
            return None
        self._profile_refresh_after[did] = time.monotonic() + 1800
        body = {"did": did, "model": model, "uid": str(self.uid),
                "deviceFlag": 1, "timestamp": int(time.time() * 1000)}
        try:
            response = await self._read(ROUTES["get_pets"].path, "Pet profiles", body)
        except MovaError:
            return None
        if response.get("code") not in (0, 200) or response.get("success") is False:
            return None
        avatar_references = {}
        profiles = parse_profiles(response.get("data"), avatar_references)
        if profiles is not None:
            self._profile_refresh_after[did] = time.monotonic() + 21600
            return profiles, avatar_references
        return None

    async def _snapshot(self) -> dict[str, dict]:
        devices = await self.devices()
        if not devices:
            raise MovaError("No supported MOVA Pet devices")
        result = {}
        for did, model in devices.items():
            try:
                if profile(model).verification == "unmapped":
                    result[did] = {"model": model}
                elif model == FEEDER:
                    properties = await self.cached((did,"properties"), 600, lambda: self.feeder(did))
                    if not any("value" in row for row in properties.values()):
                        raise MovaError("Feeder: no readable values")
                    history = await self.cached((did,"feed_history"),300,lambda: self.event_history(did,4,1))
                    result[did] = {"model": model, "properties": properties, "feed_history": history}
                elif model in (LITTERBOX,PRIME):
                    result[did] = {"model": model, **await self.litterbox(did), "litter_properties": await self.cached((did,"litter_settings"),3600,lambda: self.read_groups(did,{3:(11,)}))}
                    if model==LITTERBOX:
                        try:
                            result[did]["consumables"] = await self.cached((did,"consumables"),21600,lambda: self.consumables(did))
                        except (MovaAuthError,MovaBackoff):
                            raise
                        except MovaError:
                            result[did]["consumables"]={"status":"error"}
            except (MovaAuthError, MovaBackoff):
                raise
            except MovaError as error:
                result[did] = {"model": model, "error": str(error)}
        for did, device in result.items():
            if device.get("model") in (FEEDER, LITTERBOX, PRIME) and "error" not in device:
                if (response := await self._refresh_profiles(did, device["model"])) is not None:
                    device["pet_profiles"], device["avatar_references"] = response
        return result

    async def snapshot(self) -> dict[str, dict]:
        async with self.batch_lock:
            return await self._snapshot()
