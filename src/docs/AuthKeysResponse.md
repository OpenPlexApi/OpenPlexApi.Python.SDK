# AuthKeysResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**keys** | [**List[AuthKey]**](AuthKey.md) |  | [optional] 

## Example

```python
from openplexapi.models.auth_keys_response import AuthKeysResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AuthKeysResponse from a JSON string
auth_keys_response_instance = AuthKeysResponse.from_json(json)
# print the JSON string representation of the object
print(AuthKeysResponse.to_json())

# convert the object into a dict
auth_keys_response_dict = auth_keys_response_instance.to_dict()
# create an instance of AuthKeysResponse from a dict
auth_keys_response_from_dict = AuthKeysResponse.from_dict(auth_keys_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


