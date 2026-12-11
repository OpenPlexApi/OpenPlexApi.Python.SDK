# PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**GeneratorType**](GeneratorType.md) |  | [optional] 
**changed_at** | **int** |  | [optional] 
**created_at** | **int** |  | [optional] 
**id** | **int** |  | [optional] 
**playlist_id** | **int** |  | [optional] 
**updated_at** | **int** |  | [optional] 
**uri** | **str** | The URI indicating the search for this generator | [optional] 

## Example

```python
from openplexapi.models.playlist_generators_response_media_container_all_of_play_queue_generator_inner import PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner from a JSON string
playlist_generators_response_media_container_all_of_play_queue_generator_inner_instance = PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner.to_json())

# convert the object into a dict
playlist_generators_response_media_container_all_of_play_queue_generator_inner_dict = playlist_generators_response_media_container_all_of_play_queue_generator_inner_instance.to_dict()
# create an instance of PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner from a dict
playlist_generators_response_media_container_all_of_play_queue_generator_inner_from_dict = PlaylistGeneratorsResponseMediaContainerAllOfPlayQueueGeneratorInner.from_dict(playlist_generators_response_media_container_all_of_play_queue_generator_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


