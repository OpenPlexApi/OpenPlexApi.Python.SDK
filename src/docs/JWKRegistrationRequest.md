# JWKRegistrationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**jwk** | [**Jwk**](Jwk.md) |  | [optional] 
**strong** | **bool** | Request strong authentication | [optional] [default to False]

## Example

```python
from openplexapi.models.jwk_registration_request import JWKRegistrationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of JWKRegistrationRequest from a JSON string
jwk_registration_request_instance = JWKRegistrationRequest.from_json(json)
# print the JSON string representation of the object
print(JWKRegistrationRequest.to_json())

# convert the object into a dict
jwk_registration_request_dict = jwk_registration_request_instance.to_dict()
# create an instance of JWKRegistrationRequest from a dict
jwk_registration_request_from_dict = JWKRegistrationRequest.from_dict(jwk_registration_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


