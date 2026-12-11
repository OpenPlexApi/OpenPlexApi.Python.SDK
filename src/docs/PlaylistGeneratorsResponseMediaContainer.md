# PlaylistGeneratorsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**play_queue_generator** | [**List[PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner]**](PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner.md) |  | [optional] 

## Example

```python
from openplexapi.models.playlist_generators_response_media_container import PlaylistGeneratorsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorsResponseMediaContainer from a JSON string
playlist_generators_response_media_container_instance = PlaylistGeneratorsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorsResponseMediaContainer.to_json())

# convert the object into a dict
playlist_generators_response_media_container_dict = playlist_generators_response_media_container_instance.to_dict()
# create an instance of PlaylistGeneratorsResponseMediaContainer from a dict
playlist_generators_response_media_container_from_dict = PlaylistGeneratorsResponseMediaContainer.from_dict(playlist_generators_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


