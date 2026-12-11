# TokenExchangeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_identifier** | **str** |  | [optional] 
**jwt** | **str** | JWT token for device authentication | [optional] 
**scope** | **str** | Requested scope for the token | [optional] 

## Example

```python
from openplexapi.models.token_exchange_request import TokenExchangeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of TokenExchangeRequest from a JSON string
token_exchange_request_instance = TokenExchangeRequest.from_json(json)
# print the JSON string representation of the object
print(TokenExchangeRequest.to_json())

# convert the object into a dict
token_exchange_request_dict = token_exchange_request_instance.to_dict()
# create an instance of TokenExchangeRequest from a dict
token_exchange_request_from_dict = TokenExchangeRequest.from_dict(token_exchange_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


