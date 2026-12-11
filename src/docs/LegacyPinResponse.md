# LegacyPinResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auth_token** | **str** | The Plex authentication token | [optional] 
**client_identifier** | **str** |  | [optional] 
**code** | **str** | The 4-character PIN code | [optional] 
**expires_in** | **int** |  | [optional] 
**id** | **int** | The PIN ID | [optional] 
**trusted** | **bool** |  | [optional] 

## Example

```python
from openplexapi.models.legacy_pin_response import LegacyPinResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyPinResponse from a JSON string
legacy_pin_response_instance = LegacyPinResponse.from_json(json)
# print the JSON string representation of the object
print(LegacyPinResponse.to_json())

# convert the object into a dict
legacy_pin_response_dict = legacy_pin_response_instance.to_dict()
# create an instance of LegacyPinResponse from a dict
legacy_pin_response_from_dict = LegacyPinResponse.from_dict(legacy_pin_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


