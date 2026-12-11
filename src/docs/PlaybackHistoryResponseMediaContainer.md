# PlaybackHistoryResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**metadata** | [**List[PlaybackHistoryMetadata]**](PlaybackHistoryMetadata.md) |  | [optional] 

## Example

```python
from openplexapi.models.playback_history_response_media_container import PlaybackHistoryResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of PlaybackHistoryResponseMediaContainer from a JSON string
playback_history_response_media_container_instance = PlaybackHistoryResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(PlaybackHistoryResponseMediaContainer.to_json())

# convert the object into a dict
playback_history_response_media_container_dict = playback_history_response_media_container_instance.to_dict()
# create an instance of PlaybackHistoryResponseMediaContainer from a dict
playback_history_response_media_container_from_dict = PlaybackHistoryResponseMediaContainer.from_dict(playback_history_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


