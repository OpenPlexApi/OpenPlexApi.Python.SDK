# FriendsResponseUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**id** | **int** |  | [optional] 
**thumb** | **str** |  | [optional] 
**username** | **str** |  | [optional] 
**uuid** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.friends_response_user import FriendsResponseUser

# TODO update the JSON string below
json = "{}"
# create an instance of FriendsResponseUser from a JSON string
friends_response_user_instance = FriendsResponseUser.from_json(json)
# print the JSON string representation of the object
print(FriendsResponseUser.to_json())

# convert the object into a dict
friends_response_user_dict = friends_response_user_instance.to_dict()
# create an instance of FriendsResponseUser from a dict
friends_response_user_from_dict = FriendsResponseUser.from_dict(friends_response_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


