# LegacyUsersResponseMediaContainer

Container holding user and server details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**friendly_name** | **str** | The friendly name of the Plex instance. | 
**identifier** | **str** |  | 
**machine_identifier** | **str** | Unique Machine identifier of the Plex server. | 
**size** | **int** | Number of users in the current response. | 
**total_size** | **int** | Total number of users. | 
**user** | [**List[LegacyUsersResponseUser]**](LegacyUsersResponseUser.md) | List of users with access to the Plex server. | 

## Example

```python
from openplexapi.models.legacy_users_response_media_container import LegacyUsersResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyUsersResponseMediaContainer from a JSON string
legacy_users_response_media_container_instance = LegacyUsersResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LegacyUsersResponseMediaContainer.to_json())

# convert the object into a dict
legacy_users_response_media_container_dict = legacy_users_response_media_container_instance.to_dict()
# create an instance of LegacyUsersResponseMediaContainer from a dict
legacy_users_response_media_container_from_dict = LegacyUsersResponseMediaContainer.from_dict(legacy_users_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


