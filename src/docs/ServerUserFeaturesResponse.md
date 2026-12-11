# ServerUserFeaturesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**features** | [**List[Feature]**](Feature.md) |  | [optional] 

## Example

```python
from openplexapi.models.server_user_features_response import ServerUserFeaturesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ServerUserFeaturesResponse from a JSON string
server_user_features_response_instance = ServerUserFeaturesResponse.from_json(json)
# print the JSON string representation of the object
print(ServerUserFeaturesResponse.to_json())

# convert the object into a dict
server_user_features_response_dict = server_user_features_response_instance.to_dict()
# create an instance of ServerUserFeaturesResponse from a dict
server_user_features_response_from_dict = ServerUserFeaturesResponse.from_dict(server_user_features_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


