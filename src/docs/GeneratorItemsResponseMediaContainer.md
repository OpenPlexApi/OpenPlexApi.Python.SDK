# GeneratorItemsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**metadata** | [**GeneratorItemsResponseMediaContainerAllOfMetadata**](GeneratorItemsResponseMediaContainerAllOfMetadata.md) |  | [optional] 

## Example

```python
from openplexapi.models.generator_items_response_media_container import GeneratorItemsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of GeneratorItemsResponseMediaContainer from a JSON string
generator_items_response_media_container_instance = GeneratorItemsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(GeneratorItemsResponseMediaContainer.to_json())

# convert the object into a dict
generator_items_response_media_container_dict = generator_items_response_media_container_instance.to_dict()
# create an instance of GeneratorItemsResponseMediaContainer from a dict
generator_items_response_media_container_from_dict = GeneratorItemsResponseMediaContainer.from_dict(generator_items_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


