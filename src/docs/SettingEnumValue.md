# SettingEnumValue

A value the setting accepts.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.setting_enum_value import SettingEnumValue

# TODO update the JSON string below
json = "{}"
# create an instance of SettingEnumValue from a JSON string
setting_enum_value_instance = SettingEnumValue.from_json(json)
# print the JSON string representation of the object
print(SettingEnumValue.to_json())

# convert the object into a dict
setting_enum_value_dict = setting_enum_value_instance.to_dict()
# create an instance of SettingEnumValue from a dict
setting_enum_value_from_dict = SettingEnumValue.from_dict(setting_enum_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


