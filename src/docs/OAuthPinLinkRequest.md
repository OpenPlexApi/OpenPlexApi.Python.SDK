# OAuthPinLinkRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auth_token** | **str** |  | [optional] 
**pin** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.o_auth_pin_link_request import OAuthPinLinkRequest

# TODO update the JSON string below
json = "{}"
# create an instance of OAuthPinLinkRequest from a JSON string
o_auth_pin_link_request_instance = OAuthPinLinkRequest.from_json(json)
# print the JSON string representation of the object
print(OAuthPinLinkRequest.to_json())

# convert the object into a dict
o_auth_pin_link_request_dict = o_auth_pin_link_request_instance.to_dict()
# create an instance of OAuthPinLinkRequest from a dict
o_auth_pin_link_request_from_dict = OAuthPinLinkRequest.from_dict(o_auth_pin_link_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


