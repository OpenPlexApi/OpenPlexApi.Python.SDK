# ActivePlaybackSessionResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**metadata** | [**List[ActivePlaybackMetadata]**](ActivePlaybackMetadata.md) |  | [optional] 

## Example

```python
from openplexapi.models.active_playback_session_response_media_container import ActivePlaybackSessionResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of ActivePlaybackSessionResponseMediaContainer from a JSON string
active_playback_session_response_media_container_instance = ActivePlaybackSessionResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(ActivePlaybackSessionResponseMediaContainer.to_json())

# convert the object into a dict
active_playback_session_response_media_container_dict = active_playback_session_response_media_container_instance.to_dict()
# create an instance of ActivePlaybackSessionResponseMediaContainer from a dict
active_playback_session_response_media_container_from_dict = ActivePlaybackSessionResponseMediaContainer.from_dict(active_playback_session_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


