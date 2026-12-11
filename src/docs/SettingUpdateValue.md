# SettingUpdateValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **float** | Where the range starts. | 
**end** | **float** | Where the range ends. | 

## Example

```python
from openplexapi.models.setting_update_value import SettingUpdateValue

# TODO update the JSON string below
json = "{}"
# create an instance of SettingUpdateValue from a JSON string
setting_update_value_instance = SettingUpdateValue.from_json(json)
# print the JSON string representation of the object
print(SettingUpdateValue.to_json())

# convert the object into a dict
setting_update_value_dict = setting_update_value_instance.to_dict()
# create an instance of SettingUpdateValue from a dict
setting_update_value_from_dict = SettingUpdateValue.from_dict(setting_update_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


