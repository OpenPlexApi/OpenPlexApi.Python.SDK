# LegacyUsersResponseUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | User&#39;s display name. | 
**allow_camera_upload** | [**LegacyUsersResponseUserAllowCameraUpload**](LegacyUsersResponseUserAllowCameraUpload.md) |  | [default to LegacyUsersResponseUserAllowCameraUpload.NUMBER_Disable]
**allow_channels** | [**LegacyUsersResponseUserAllowChannels**](LegacyUsersResponseUserAllowChannels.md) |  | [default to LegacyUsersResponseUserAllowChannels.NUMBER_Disable]
**allow_subtitle_admin** | [**LegacyUsersResponseUserAllowSubtitleAdmin**](LegacyUsersResponseUserAllowSubtitleAdmin.md) |  | [default to LegacyUsersResponseUserAllowSubtitleAdmin.NUMBER_Disable]
**allow_sync** | [**LegacyUsersResponseUserAllowSync**](LegacyUsersResponseUserAllowSync.md) |  | [default to LegacyUsersResponseUserAllowSync.NUMBER_Disable]
**allow_tuners** | [**LegacyUsersResponseUserAllowTuners**](LegacyUsersResponseUserAllowTuners.md) |  | [default to LegacyUsersResponseUserAllowTuners.NUMBER_Disable]
**email** | **str** | User&#39;s email address. | 
**filter_all** | **str** | Filters applied for all content. | [optional] 
**filter_movies** | **str** | Filters applied for movies. | [optional] 
**filter_music** | **str** | Filters applied for music. | [optional] 
**filter_photos** | **str** | Filters applied for photos. | [optional] 
**filter_television** | **str** | Filters applied for television. | [optional] 
**home** | [**LegacyUsersResponseUserHome**](LegacyUsersResponseUserHome.md) |  | [default to LegacyUsersResponseUserHome.NUMBER_Disable]
**id** | **int** | User&#39;s unique ID. | 
**protected** | [**LegacyUsersResponseUserProtected**](LegacyUsersResponseUserProtected.md) |  | [default to LegacyUsersResponseUserProtected.NUMBER_Disable]
**recommendations_playlist_id** | **str** | ID of the user&#39;s recommendation playlist. | [optional] 
**restricted** | [**LegacyUsersResponseUserRestricted**](LegacyUsersResponseUserRestricted.md) |  | [default to LegacyUsersResponseUserRestricted.NUMBER_Disable]
**server** | [**List[LegacyUsersResponseUserServerItem]**](LegacyUsersResponseUserServerItem.md) | List of servers owned by the user. | 
**thumb** | **str** | URL to the user&#39;s avatar image. | 
**username** | **str** | User&#39;s username. | 

## Example

```python
from openplexapi.models.legacy_users_response_user import LegacyUsersResponseUser

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyUsersResponseUser from a JSON string
legacy_users_response_user_instance = LegacyUsersResponseUser.from_json(json)
# print the JSON string representation of the object
print(LegacyUsersResponseUser.to_json())

# convert the object into a dict
legacy_users_response_user_dict = legacy_users_response_user_instance.to_dict()
# create an instance of LegacyUsersResponseUser from a dict
legacy_users_response_user_from_dict = LegacyUsersResponseUser.from_dict(legacy_users_response_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


