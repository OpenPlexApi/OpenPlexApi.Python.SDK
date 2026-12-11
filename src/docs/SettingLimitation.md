# SettingLimitation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**SettingLimitationType**](SettingLimitationType.md) |  | 

## Example

```python
from openplexapi.models.setting_limitation import SettingLimitation

# TODO update the JSON string below
json = "{}"
# create an instance of SettingLimitation from a JSON string
setting_limitation_instance = SettingLimitation.from_json(json)
# print the JSON string representation of the object
print(SettingLimitation.to_json())

# convert the object into a dict
setting_limitation_dict = setting_limitation_instance.to_dict()
# create an instance of SettingLimitation from a dict
setting_limitation_from_dict = SettingLimitation.from_dict(setting_limitation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


