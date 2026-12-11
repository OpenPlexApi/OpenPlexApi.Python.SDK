# OAuthPinStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auth_token** | **str** |  | [optional] 
**client_identifier** | **str** |  | [optional] 
**code** | **str** |  | [optional] 
**created_at** | **str** |  | [optional] 
**expires_at** | **str** |  | [optional] 
**expires_in** | **int** |  | [optional] 
**id** | **int** |  | [optional] 
**new_registration** | **bool** | Whether the linked device is newly registered; null was observed for unlinked PINs. | [optional] 
**pms_identifier** | **str** |  | [optional] 
**pms_version** | **str** |  | [optional] 
**product** | **str** |  | [optional] 
**qr** | **str** |  | [optional] 
**trusted** | **bool** |  | [optional] 
**location** | [**GeoIPResponse**](GeoIPResponse.md) |  | [optional] 

## Example

```python
from openplexapi.models.o_auth_pin_status_response import OAuthPinStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OAuthPinStatusResponse from a JSON string
o_auth_pin_status_response_instance = OAuthPinStatusResponse.from_json(json)
# print the JSON string representation of the object
print(OAuthPinStatusResponse.to_json())

# convert the object into a dict
o_auth_pin_status_response_dict = o_auth_pin_status_response_instance.to_dict()
# create an instance of OAuthPinStatusResponse from a dict
o_auth_pin_status_response_from_dict = OAuthPinStatusResponse.from_dict(o_auth_pin_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


