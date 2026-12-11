# SettingsMeta


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group** | [**List[SettingLabelValue]**](SettingLabelValue.md) |  | [optional] 
**category** | [**List[SettingLabelValue]**](SettingLabelValue.md) | Categories in order of first appearance among settings. | [optional] 
**value_type** | [**List[SettingValueType]**](SettingValueType.md) |  | [optional] 
**flag** | [**List[SettingValue]**](SettingValue.md) |  | [optional] 
**dependency_condition** | [**List[SettingValue]**](SettingValue.md) |  | [optional] 
**limitation_type** | [**List[SettingLabelValue]**](SettingLabelValue.md) | Every limitation reason, including reasons not currently applicable. | [optional] 

## Example

```python
from openplexapi.models.settings_meta import SettingsMeta

# TODO update the JSON string below
json = "{}"
# create an instance of SettingsMeta from a JSON string
settings_meta_instance = SettingsMeta.from_json(json)
# print the JSON string representation of the object
print(SettingsMeta.to_json())

# convert the object into a dict
settings_meta_dict = settings_meta_instance.to_dict()
# create an instance of SettingsMeta from a dict
settings_meta_from_dict = SettingsMeta.from_dict(settings_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


