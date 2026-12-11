# FriendsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**users** | [**List[FriendsResponseUser]**](FriendsResponseUser.md) |  | [optional] 

## Example

```python
from openplexapi.models.friends_response import FriendsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of FriendsResponse from a JSON string
friends_response_instance = FriendsResponse.from_json(json)
# print the JSON string representation of the object
print(FriendsResponse.to_json())

# convert the object into a dict
friends_response_dict = friends_response_instance.to_dict()
# create an instance of FriendsResponse from a dict
friends_response_from_dict = FriendsResponse.from_dict(friends_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


