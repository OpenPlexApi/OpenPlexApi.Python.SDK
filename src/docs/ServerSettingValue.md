# ServerSettingValue

Chosen value. Absent while the setting stands at its default, when defaultValue is in force, and never present for a list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **float** | Where the range starts. | 
**end** | **float** | Where the range ends. | 

## Example

```python
from openplexapi.models.server_setting_value import ServerSettingValue

# TODO update the JSON string below
json = "{}"
# create an instance of ServerSettingValue from a JSON string
server_setting_value_instance = ServerSettingValue.from_json(json)
# print the JSON string representation of the object
print(ServerSettingValue.to_json())

# convert the object into a dict
server_setting_value_dict = server_setting_value_instance.to_dict()
# create an instance of ServerSettingValue from a dict
server_setting_value_from_dict = ServerSettingValue.from_dict(server_setting_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


