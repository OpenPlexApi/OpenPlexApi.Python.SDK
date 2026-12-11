# LibrarySectionsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**allow_sync** | [**AllowSync**](AllowSync.md) |  | [optional] 
**directory** | [**List[LibrarySection]**](LibrarySection.md) |  | [optional] 
**title1** | **str** | Typically just \&quot;Plex Library\&quot; | [optional] 

## Example

```python
from openplexapi.models.library_sections_response_media_container import LibrarySectionsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionsResponseMediaContainer from a JSON string
library_sections_response_media_container_instance = LibrarySectionsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionsResponseMediaContainer.to_json())

# convert the object into a dict
library_sections_response_media_container_dict = library_sections_response_media_container_instance.to_dict()
# create an instance of LibrarySectionsResponseMediaContainer from a dict
library_sections_response_media_container_from_dict = LibrarySectionsResponseMediaContainer.from_dict(library_sections_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


