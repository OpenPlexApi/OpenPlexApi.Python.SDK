# LegacyLibrarySectionResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content** | **str** | The flavors of directory found here:   - Primary: (e.g. all, On Deck) These are still used in some clients to provide \&quot;shortcuts\&quot; to subsets of media. However, with the exception of On Deck, all of them can be created by media queries, and the desire is to allow these to be customized by users.   - Secondary: These are marked with &#x60;\&quot;secondary\&quot;: true&#x60; and were used by old clients to provide nested menus allowing for primative (but structured) navigation.   - Special: There is a By Folder entry which allows browsing the media by the underlying filesystem structure, and there&#39;s a completely obsolete entry marked &#x60;\&quot;search\&quot;: true&#x60; which used to be used to allow clients to build search dialogs on the fly. | [optional] 
**allow_sync** | [**AllowSync**](AllowSync.md) |  | [optional] 
**art** | **str** |  | [optional] 
**directory** | [**List[Metadata]**](Metadata.md) |  | [optional] 
**identifier** | **str** |  | [optional] 
**library_section_id** | **int** | Numeric identifier of the library section containing these items. | [optional] 
**media_tag_prefix** | **str** |  | [optional] 
**media_tag_version** | **int** |  | [optional] 
**size** | **int** |  | [optional] 
**sort_asc** | **bool** |  | [optional] 
**thumb** | **str** |  | [optional] 
**title1** | **str** |  | [optional] 
**view_group** | **str** | The view group for this listing. | [optional] 
**view_mode** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.legacy_library_section_response_media_container import LegacyLibrarySectionResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyLibrarySectionResponseMediaContainer from a JSON string
legacy_library_section_response_media_container_instance = LegacyLibrarySectionResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LegacyLibrarySectionResponseMediaContainer.to_json())

# convert the object into a dict
legacy_library_section_response_media_container_dict = legacy_library_section_response_media_container_instance.to_dict()
# create an instance of LegacyLibrarySectionResponseMediaContainer from a dict
legacy_library_section_response_media_container_from_dict = LegacyLibrarySectionResponseMediaContainer.from_dict(legacy_library_section_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


