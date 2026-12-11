# PlaylistGeneratorResponseMediaContainerAllOfItemInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | [**GeneratorType**](GeneratorType.md) |  | [optional] 
**composite** | **str** | The composite thumbnail image path | [optional] 
**device** | [**PlaylistGeneratorResponseMediaContainerAllOfItemInnerDevice**](PlaylistGeneratorResponseMediaContainerAllOfItemInnerDevice.md) |  | [optional] 
**id** | **int** |  | [optional] 
**location** | [**PlaylistGeneratorResponseMediaContainerAllOfItemInnerLocation**](PlaylistGeneratorResponseMediaContainerAllOfItemInnerLocation.md) |  | [optional] 
**media_settings** | [**PlaylistGeneratorSettings**](PlaylistGeneratorSettings.md) |  | [optional] 
**policy** | [**PlaylistGeneratorPolicy**](PlaylistGeneratorPolicy.md) |  | [optional] 
**status** | [**PlaylistGeneratorStatus**](PlaylistGeneratorStatus.md) |  | [optional] 
**target** | **str** |  | [optional] 
**target_tag_id** | **int** | The tag of this generator&#39;s settings | [optional] 

## Example

```python
from openplexapi.models.playlist_generator_response_media_container_all_of_item_inner import PlaylistGeneratorResponseMediaContainerAllOfItemInner

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorResponseMediaContainerAllOfItemInner from a JSON string
playlist_generator_response_media_container_all_of_item_inner_instance = PlaylistGeneratorResponseMediaContainerAllOfItemInner.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorResponseMediaContainerAllOfItemInner.to_json())

# convert the object into a dict
playlist_generator_response_media_container_all_of_item_inner_dict = playlist_generator_response_media_container_all_of_item_inner_instance.to_dict()
# create an instance of PlaylistGeneratorResponseMediaContainerAllOfItemInner from a dict
playlist_generator_response_media_container_all_of_item_inner_from_dict = PlaylistGeneratorResponseMediaContainerAllOfItemInner.from_dict(playlist_generator_response_media_container_all_of_item_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


