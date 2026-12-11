# SettingDefaultValue

Value the setting takes when none has been chosen.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **float** | Where the range starts. | 
**end** | **float** | Where the range ends. | 

## Example

```python
from openplexapi.models.setting_default_value import SettingDefaultValue

# TODO update the JSON string below
json = "{}"
# create an instance of SettingDefaultValue from a JSON string
setting_default_value_instance = SettingDefaultValue.from_json(json)
# print the JSON string representation of the object
print(SettingDefaultValue.to_json())

# convert the object into a dict
setting_default_value_dict = setting_default_value_instance.to_dict()
# create an instance of SettingDefaultValue from a dict
setting_default_value_from_dict = SettingDefaultValue.from_dict(setting_default_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


