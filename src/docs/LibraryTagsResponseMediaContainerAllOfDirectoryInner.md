# LibraryTagsResponseMediaContainerAllOfDirectoryInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | **str** | A filter parameter for querying other items with this tag. | [optional] 
**id** | **int** |  | [optional] 
**tag** | **str** | The name of the tag. | [optional] 
**tag_key** | **str** | Plex identifier for this tag across servers and plex.tv. | [optional] 
**tag_type** | **int** | The type of the tag | [optional] 
**thumb** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.library_tags_response_media_container_all_of_directory_inner import LibraryTagsResponseMediaContainerAllOfDirectoryInner

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryTagsResponseMediaContainerAllOfDirectoryInner from a JSON string
library_tags_response_media_container_all_of_directory_inner_instance = LibraryTagsResponseMediaContainerAllOfDirectoryInner.from_json(json)
# print the JSON string representation of the object
print(LibraryTagsResponseMediaContainerAllOfDirectoryInner.to_json())

# convert the object into a dict
library_tags_response_media_container_all_of_directory_inner_dict = library_tags_response_media_container_all_of_directory_inner_instance.to_dict()
# create an instance of LibraryTagsResponseMediaContainerAllOfDirectoryInner from a dict
library_tags_response_media_container_all_of_directory_inner_from_dict = LibraryTagsResponseMediaContainerAllOfDirectoryInner.from_dict(library_tags_response_media_container_all_of_directory_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


