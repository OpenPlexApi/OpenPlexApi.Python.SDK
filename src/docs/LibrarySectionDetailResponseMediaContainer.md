# LibrarySectionDetailResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**allow_sync** | [**AllowSync**](AllowSync.md) |  | [optional] 
**art** | **str** |  | [optional] 
**content** | **str** | The flavors of directory found here:   - Primary: (e.g. all, On Deck) These are still used in some clients to provide \&quot;shortcuts\&quot; to subsets of media. However, with the exception of On Deck, all of them can be created by media queries, and the desire is to allow these to be customized by users.   - Secondary: These are marked with &#x60;\&quot;secondary\&quot;: true&#x60; and were used by old clients to provide nested menus allowing for primative (but structured) navigation.   - Special: There is a By Folder entry which allows browsing the media by the underlying filesystem structure, and there&#39;s a completely obsolete entry marked &#x60;\&quot;search\&quot;: true&#x60; which used to be used to allow clients to build search dialogs on the fly. | [optional] 
**directory** | [**List[Metadata]**](Metadata.md) |  | [optional] 
**library_section_id** | **int** | Numeric identifier of the library section containing these items. | [optional] 
**media_tag_prefix** | **str** |  | [optional] 
**media_tag_version** | **int** |  | [optional] 
**sort_asc** | **bool** |  | [optional] 
**thumb** | **str** |  | [optional] 
**title1** | **str** |  | [optional] 
**view_group** | **str** | The view group for this listing. | [optional] 
**view_mode** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.library_section_detail_response_media_container import LibrarySectionDetailResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionDetailResponseMediaContainer from a JSON string
library_section_detail_response_media_container_instance = LibrarySectionDetailResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionDetailResponseMediaContainer.to_json())

# convert the object into a dict
library_section_detail_response_media_container_dict = library_section_detail_response_media_container_instance.to_dict()
# create an instance of LibrarySectionDetailResponseMediaContainer from a dict
library_section_detail_response_media_container_from_dict = LibrarySectionDetailResponseMediaContainer.from_dict(library_section_detail_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


