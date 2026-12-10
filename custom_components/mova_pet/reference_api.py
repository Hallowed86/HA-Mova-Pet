"""LR10 app route registry, based on marcschwaiger/ha-mova-lr10 (MIT).
Only explicitly read-only entries may be called by the research client.
No device mutations, uploads, resets or firmware updates are exposed.
"""
from dataclasses import dataclass

LITTER = '/mova/mova-pet/mova-pet-cat-litter/'
BASE = '/mova/mova-pet/mova-pet-base/'
@dataclass(frozen=True)
class Route:
    method: str
    path: str
    read_only: bool

# Names and paths are protocol identifiers, not a second cloud client.
_READ = {
 'get_abnormalities':'userPet/getAbnormalCollection',
 'get_pets':'userPet/info',
 'get_pet_devices':'userPet/queryDeviceList',
 'get_pet_device_relations':'petDeviceRel/queryList',
 'get_visits':'visitToilet/detail',
 'get_current_visits':'visitToilet/currentInfo',
 'get_visit':'visitToilet/info',
 'get_device_abnormal_visits':'visitToilet/byDid/abnormal',
 'get_pet_abnormal_visits':'visitToilet/byPetId/abnormal',
 'get_daily_weight':'visitToilet/byPetId/queryDailyFinalWeight',
 'get_daily_visit_times':'visitToilet/byPetId/queryDailyVisitTimes',
 'get_toilet_status':'visitToilet/byPetId/queryToiletStatus',
 'get_toilet_count':'visitToilet/byPetId/queryToiletCount',
 'get_health_records':'visitToilet/queryHealthRecord',
 'get_consumables':'consumeMaterial/getMaterialRemainDays',
 'get_notifications':'noticeSwitch/query',
 'get_prompt_settings':'promptManageInfo/queryList',
 'get_device_info':'deviceInfo/query',
 'get_pet_reference_info':'pet/info',
 'get_leveling_gears':'catLitter/smoothGear/queryList',
}
_WRITE = {
 'save_pet':'userPet/saveOrUpdate', 'delete_pet':'userPet/delete/{pet_id}',
 'bind_pet':'petDeviceRel/save', 'unbind_pet':'petDeviceRel/delete',
 'match_visit':'visitToilet/match', 'delete_visit':'visitToilet/delete',
 'update_visit_status':'visitToilet/updateToiletStatus',
 'save_calendar_status':'visitToilet/byPetId/saveCalendarToiletStatus',
 'save_health_record':'visitToilet/saveHealthRecord', 'delete_health_record':'visitToilet/deleteHealthRecord',
 'save_notifications':'noticeSwitch/save', 'save_prompt_settings':'promptManageInfo/saveBatch',
 'save_device_info':'deviceInfo/save', 'lock_device_region':'deviceInfo/lockRegion',
 'force_firmware_upgrade':'deviceInfo/forceUpgrade',
 'remove_device_from_pet_service':'userPet/deleteDevice',
 'request_pet_avatar_upload':'userPet/uploadAvatarOss', 'send_user_operation':'userOperation/send',
}
ROUTES = {name:Route('GET' if name=='get_current_visits' else 'POST', LITTER+path, True) for name,path in _READ.items()}
ROUTES.update({name:Route('POST',LITTER+path,False) for name,path in _WRITE.items()})
ROUTES.update({
 'get_plugin_update_content':Route('POST',BASE+'device/info/getDevicePluginUpdateContent',True),
 'save_user_device_setting':Route('POST',BASE+'device/info/saveUserDeviceSetting',False),
 'batch_bind_pet':Route('POST',BASE+'petDeviceRel/saveOnePetToDeviceBatch',False),
})
# Known simple device-scoped reads only; routes requiring record/pet IDs are deferred.
PROBES = ('get_pets','get_abnormalities','get_notifications','get_device_info',
          'get_leveling_gears','get_pet_device_relations','get_pet_devices',
          'get_device_abnormal_visits','get_prompt_settings','get_plugin_update_content',
          'get_pet_reference_info','get_health_records')
PET_REQUIRED = frozenset(('get_pet_abnormal_visits','get_daily_weight','get_daily_visit_times','get_toilet_status','get_toilet_count'))
# Other reference transport routes are documented, not substituted for working v0.1.5 transport.
TRANSPORT = ('/dreame-auth/oauth/token','/dreame-user-iot/iotuserbind/device/listV2',
             '/dreame-user-iot/iotuserbind/device/info','/dreame-iot-com{host}/device/sendCommand')
