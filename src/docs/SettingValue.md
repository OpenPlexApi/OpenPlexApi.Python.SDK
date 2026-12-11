# SettingValue

The current value of this setting

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.setting_value import SettingValue

# TODO update the JSON string below
json = "{}"
# create an instance of SettingValue from a JSON string
setting_value_instance = SettingValue.from_json(json)
# print the JSON string representation of the object
print(SettingValue.to_json())

# convert the object into a dict
setting_value_dict = setting_value_instance.to_dict()
# create an instance of SettingValue from a dict
setting_value_from_dict = SettingValue.from_dict(setting_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


