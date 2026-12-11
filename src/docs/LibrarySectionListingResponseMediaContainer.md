# LibrarySectionListingResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**library_section_id** | **int** | Numeric identifier of the library section containing these items. | [optional] 
**library_section_title** | **str** | Display title of the library section. | [optional] 
**library_section_uuid** | **str** | UUID identifying the library section. | [optional] 
**metadata** | [**List[ListedMetadata]**](ListedMetadata.md) |  | [optional] 
**directory** | [**List[ListedMetadata]**](ListedMetadata.md) |  | [optional] 
**photo** | [**List[ListedMetadata]**](ListedMetadata.md) |  | [optional] 
**video** | [**List[ListedMetadata]**](ListedMetadata.md) |  | [optional] 
**meta** | [**ResultMeta**](ResultMeta.md) |  | [optional] 
**view_group** | **str** | The view group for this listing. | [optional] 

## Example

```python
from openplexapi.models.library_section_listing_response_media_container import LibrarySectionListingResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionListingResponseMediaContainer from a JSON string
library_section_listing_response_media_container_instance = LibrarySectionListingResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionListingResponseMediaContainer.to_json())

# convert the object into a dict
library_section_listing_response_media_container_dict = library_section_listing_response_media_container_instance.to_dict()
# create an instance of LibrarySectionListingResponseMediaContainer from a dict
library_section_listing_response_media_container_from_dict = LibrarySectionListingResponseMediaContainer.from_dict(library_section_listing_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


