# LibrarySectionsFallbackResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**directory** | [**List[LibrarySection]**](LibrarySection.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_sections_fallback_response_media_container import LibrarySectionsFallbackResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionsFallbackResponseMediaContainer from a JSON string
library_sections_fallback_response_media_container_instance = LibrarySectionsFallbackResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionsFallbackResponseMediaContainer.to_json())

# convert the object into a dict
library_sections_fallback_response_media_container_dict = library_sections_fallback_response_media_container_instance.to_dict()
# create an instance of LibrarySectionsFallbackResponseMediaContainer from a dict
library_sections_fallback_response_media_container_from_dict = LibrarySectionsFallbackResponseMediaContainer.from_dict(library_sections_fallback_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


