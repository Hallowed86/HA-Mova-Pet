"""Constants for the Mova Pet integration."""

from .device_profiles import PROFILES

DOMAIN = "mova_pet"
FEEDER = "mova.feeder.q2503"
LITTERBOX = "mova.litterbox.q2507"
PRIME = "mova.litterbox.q2504w"
MODELS = {model: item.name for model, item in PROFILES.items()}
CONF_REGION = "region"
DEFAULT_REGION = "eu"
# Region -> HTTPS origin and country field used at sign-in.
SERVERS = {
    "eu": ("https://eu.iot.mova-tech.com:13267", "DE"),
    "us": ("https://us.iot.mova-tech.com:13267", "US"),
    "cn": ("https://cn.iot.mova-tech.com:13267", "CN"),
}

VISIT_BACKFILL_DAYS = 30

BOWL_MISSING = 1 << 10

CONF_SHOW_SIDEBAR = "show_sidebar"
CONF_LOCAL_CATS = "local_cats"
