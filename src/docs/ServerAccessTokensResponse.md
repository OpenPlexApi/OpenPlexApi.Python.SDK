# ServerAccessTokensResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_tokens** | [**List[ServerAccessToken]**](ServerAccessToken.md) |  | [optional] 

## Example

```python
from openplexapi.models.server_access_tokens_response import ServerAccessTokensResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ServerAccessTokensResponse from a JSON string
server_access_tokens_response_instance = ServerAccessTokensResponse.from_json(json)
# print the JSON string representation of the object
print(ServerAccessTokensResponse.to_json())

# convert the object into a dict
server_access_tokens_response_dict = server_access_tokens_response_instance.to_dict()
# create an instance of ServerAccessTokensResponse from a dict
server_access_tokens_response_from_dict = ServerAccessTokensResponse.from_dict(server_access_tokens_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


