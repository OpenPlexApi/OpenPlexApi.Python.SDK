# ServerAccessToken


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expires_at** | **str** |  | [optional] 
**scope** | **str** |  | [optional] 
**token** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.server_access_token import ServerAccessToken

# TODO update the JSON string below
json = "{}"
# create an instance of ServerAccessToken from a JSON string
server_access_token_instance = ServerAccessToken.from_json(json)
# print the JSON string representation of the object
print(ServerAccessToken.to_json())

# convert the object into a dict
server_access_token_dict = server_access_token_instance.to_dict()
# create an instance of ServerAccessToken from a dict
server_access_token_from_dict = ServerAccessToken.from_dict(server_access_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


