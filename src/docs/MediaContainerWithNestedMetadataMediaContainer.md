# MediaContainerWithNestedMetadataMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**metadata_item** | [**List[Items]**](Items.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_nested_metadata_media_container import MediaContainerWithNestedMetadataMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithNestedMetadataMediaContainer from a JSON string
media_container_with_nested_metadata_media_container_instance = MediaContainerWithNestedMetadataMediaContainer.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithNestedMetadataMediaContainer.to_json())

# convert the object into a dict
media_container_with_nested_metadata_media_container_dict = media_container_with_nested_metadata_media_container_instance.to_dict()
# create an instance of MediaContainerWithNestedMetadataMediaContainer from a dict
media_container_with_nested_metadata_media_container_from_dict = MediaContainerWithNestedMetadataMediaContainer.from_dict(media_container_with_nested_metadata_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


