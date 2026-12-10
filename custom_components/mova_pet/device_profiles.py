"""Per-model capabilities; never infer hardware from a returned property alone."""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class DeviceProfile:
    name: str
    family: str
    verification: str
    sensors: tuple[str, ...]
    consumables: tuple[str, ...] = ()
    video: bool = False

FEEDER_SENSORS = ('bowl_weight','bowl_status','readable_properties','last_feed',
                  'last_feed_portions','last_feed_method','last_feed_result')
LITTER_SENSORS = ('last_toilet_visit','toilet_visits_today','toilet_visits_yesterday',
                  'urine_today','feces_today','unknown_today','mean_visit_duration',
                  'last_cleaning','raw_weight','cleaning_delay','waste_bin_report',
                  'estimated_weight')
PROFILES = {
    'mova.feeder.q2503': DeviceProfile('NutriPal 10 Ultra','feeder','device_tested',FEEDER_SENSORS,('desiccant',),True),
    'mova.litterbox.q2507': DeviceProfile('LB10 Air','litterbox','device_tested',LITTER_SENSORS+('liner_remaining',),('liner','waste_bag')),
    'mova.litterbox.q2504w': DeviceProfile('LR10 Prime','litterbox','experimental_reference',LITTER_SENSORS,('liner_candidate','deodorizer_candidate','waste_bag')),
}
UNMAPPED_FEEDER = DeviceProfile("MOVA Futterautomat", "feeder", "unmapped", ())
UNMAPPED_LITTERBOX = DeviceProfile("MOVA Katzentoilette", "litterbox", "unmapped", ())
FAMILY_PROFILES = {"feeder": UNMAPPED_FEEDER, "litterbox": UNMAPPED_LITTERBOX}
UNKNOWN = DeviceProfile('Unknown MOVA Pet','unknown','unverified',())

def profile(model):
    if model in PROFILES:
        return PROFILES[model]
    match = re.fullmatch(r"mova\.(feeder|litterbox)\.[A-Za-z0-9_-]{1,40}", model or "")
    return FAMILY_PROFILES[match[1]] if match else UNKNOWN
