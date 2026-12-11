# ServerSetting


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The setting&#39;s identifier. | 
**type** | [**ServerSettingType**](ServerSettingType.md) |  | 
**element_type** | [**SettingElementType**](SettingElementType.md) |  | [optional] 
**range_element_type** | [**SettingRangeElementType**](SettingRangeElementType.md) |  | [optional] 
**label** | **str** | User-friendly name in the language requested. | [optional] 
**summary** | **str** | Description in the language requested; absent where there is nothing to add to the label. | [optional] 
**value** | [**ServerSettingValue**](ServerSettingValue.md) |  | [optional] 
**default_value** | [**SettingDefaultValue**](SettingDefaultValue.md) |  | [optional] 
**accepts_unlisted_values** | **bool** | When true, Enum values are presets rather than the only values accepted. | [optional] 
**group** | [**ServerSettingGroup**](ServerSettingGroup.md) |  | [optional] 
**category** | **str** | What the setting concerns, used to gather related settings. | [optional] 
**flags** | [**SettingFlags**](SettingFlags.md) |  | [optional] 
**limitation** | [**List[SettingLimitation]**](SettingLimitation.md) | Reasons the setting cannot be used on this server now. | [optional] 
**depends_on** | [**List[SettingDependency]**](SettingDependency.md) | All rules must hold for this setting to apply. Evaluate the referenced setting&#39;s chosen value, or its defaultValue when value is absent. A rule cannot hold when the referenced setting has a Limitation or its own dependencies do not hold. PMS API 1.2.5 documents at most three rules per setting, dependency chains at most three links long, and no cycles. Referenced settings are visible to the caller but may belong to another group and need fetching by id. | [optional] 
**enum** | [**List[SettingEnum]**](SettingEnum.md) | Accepted values, or presets when acceptsUnlistedValues is true. | [optional] 
**item** | [**List[SettingItem]**](SettingItem.md) | Ordered entries for a list-valued setting. | [optional] 

## Example

```python
from openplexapi.models.server_setting import ServerSetting

# TODO update the JSON string below
json = "{}"
# create an instance of ServerSetting from a JSON string
server_setting_instance = ServerSetting.from_json(json)
# print the JSON string representation of the object
print(ServerSetting.to_json())

# convert the object into a dict
server_setting_dict = server_setting_instance.to_dict()
# create an instance of ServerSetting from a dict
server_setting_from_dict = ServerSetting.from_dict(server_setting_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


