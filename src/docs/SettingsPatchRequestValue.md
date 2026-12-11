# SettingsPatchRequestValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **float** | Where the range starts. | 
**end** | **float** | Where the range ends. | 

## Example

```python
from openplexapi.models.settings_patch_request_value import SettingsPatchRequestValue

# TODO update the JSON string below
json = "{}"
# create an instance of SettingsPatchRequestValue from a JSON string
settings_patch_request_value_instance = SettingsPatchRequestValue.from_json(json)
# print the JSON string representation of the object
print(SettingsPatchRequestValue.to_json())

# convert the object into a dict
settings_patch_request_value_dict = settings_patch_request_value_instance.to_dict()
# create an instance of SettingsPatchRequestValue from a dict
settings_patch_request_value_from_dict = SettingsPatchRequestValue.from_dict(settings_patch_request_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


