# SettingEnum


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | [**SettingEnumValue**](SettingEnumValue.md) |  | 
**label** | **str** | User-friendly name for the value in the requested language. | 

## Example

```python
from openplexapi.models.setting_enum import SettingEnum

# TODO update the JSON string below
json = "{}"
# create an instance of SettingEnum from a JSON string
setting_enum_instance = SettingEnum.from_json(json)
# print the JSON string representation of the object
print(SettingEnum.to_json())

# convert the object into a dict
setting_enum_dict = setting_enum_instance.to_dict()
# create an instance of SettingEnum from a dict
setting_enum_from_dict = SettingEnum.from_dict(setting_enum_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


