# SettingsErrorResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SettingsErrorResponseMediaContainer**](SettingsErrorResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.settings_error_response import SettingsErrorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SettingsErrorResponse from a JSON string
settings_error_response_instance = SettingsErrorResponse.from_json(json)
# print the JSON string representation of the object
print(SettingsErrorResponse.to_json())

# convert the object into a dict
settings_error_response_dict = settings_error_response_instance.to_dict()
# create an instance of SettingsErrorResponse from a dict
settings_error_response_from_dict = SettingsErrorResponse.from_dict(settings_error_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


