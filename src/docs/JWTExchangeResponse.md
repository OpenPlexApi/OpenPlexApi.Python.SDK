# JWTExchangeResponse

Client identity JWT exchange response. The snake_case token name is consumed by Python PlexAPI at revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd (`MyPlexJWTLogin._exchangePlexJWT`); it is not the account API's `authToken` field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auth_token** | **str** | The Plex authentication token | [optional] 

## Example

```python
from openplexapi.models.jwt_exchange_response import JWTExchangeResponse

# TODO update the JSON string below
json = "{}"
# create an instance of JWTExchangeResponse from a JSON string
jwt_exchange_response_instance = JWTExchangeResponse.from_json(json)
# print the JSON string representation of the object
print(JWTExchangeResponse.to_json())

# convert the object into a dict
jwt_exchange_response_dict = jwt_exchange_response_instance.to_dict()
# create an instance of JWTExchangeResponse from a dict
jwt_exchange_response_from_dict = JWTExchangeResponse.from_dict(jwt_exchange_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


