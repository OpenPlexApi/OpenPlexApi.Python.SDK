# LegacyUsersResponseUserServerItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**all_libraries** | [**LegacyUsersResponseUserServerItemAllLibraries**](LegacyUsersResponseUserServerItemAllLibraries.md) |  | [default to LegacyUsersResponseUserServerItemAllLibraries.NUMBER_Disable]
**id** | **int** | Unique ID of the server of the connected user | 
**last_seen_at** | **int** | Unix epoch datetime in seconds | 
**machine_identifier** | **str** | Machine identifier of the Plex server. | 
**name** | **str** | Name of the Plex server of the connected user. | 
**num_libraries** | **int** | Number of libraries in the server this user has access to. | 
**owned** | [**LegacyUsersResponseUserServerItemOwned**](LegacyUsersResponseUserServerItemOwned.md) |  | [default to LegacyUsersResponseUserServerItemOwned.NUMBER_Disable]
**pending** | [**LegacyUsersResponseUserServerItemPending**](LegacyUsersResponseUserServerItemPending.md) |  | [default to LegacyUsersResponseUserServerItemPending.NUMBER_Disable]
**server_id** | **int** | ID of the actual Plex server. | 

## Example

```python
from openplexapi.models.legacy_users_response_user_server_item import LegacyUsersResponseUserServerItem

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyUsersResponseUserServerItem from a JSON string
legacy_users_response_user_server_item_instance = LegacyUsersResponseUserServerItem.from_json(json)
# print the JSON string representation of the object
print(LegacyUsersResponseUserServerItem.to_json())

# convert the object into a dict
legacy_users_response_user_server_item_dict = legacy_users_response_user_server_item_instance.to_dict()
# create an instance of LegacyUsersResponseUserServerItem from a dict
legacy_users_response_user_server_item_from_dict = LegacyUsersResponseUserServerItem.from_dict(legacy_users_response_user_server_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


