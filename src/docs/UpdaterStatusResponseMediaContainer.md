# UpdaterStatusResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_update_version** | **int** | The version of the updater (currently &#x60;1&#x60;). | [optional] 
**can_install** | **bool** | Whether this installation supports updating through these endpoints. | [optional] 
**checked_at** | **int** | The last time an update check was performed. | [optional] 
**download_url** | **str** | Where the update is available. | [optional] 
**release** | [**List[Release]**](Release.md) |  | [optional] 
**status** | **int** | Current error code; zero means no error. | [optional] 

## Example

```python
from openplexapi.models.updater_status_response_media_container import UpdaterStatusResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of UpdaterStatusResponseMediaContainer from a JSON string
updater_status_response_media_container_instance = UpdaterStatusResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(UpdaterStatusResponseMediaContainer.to_json())

# convert the object into a dict
updater_status_response_media_container_dict = updater_status_response_media_container_instance.to_dict()
# create an instance of UpdaterStatusResponseMediaContainer from a dict
updater_status_response_media_container_from_dict = UpdaterStatusResponseMediaContainer.from_dict(updater_status_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


