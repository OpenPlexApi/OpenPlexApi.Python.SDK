# WatchlistResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**directory** | [**List[Metadata]**](Metadata.md) | Navigation folders or metadata items returned under the Directory element. | [optional] 
**metadata** | [**List[WatchlistMetadata]**](WatchlistMetadata.md) |  | [optional] 
**photo** | [**List[Metadata]**](Metadata.md) | Photo items returned under the Photo element. | [optional] 
**video** | [**List[Metadata]**](Metadata.md) | Video items, including photo-library clips, returned under the Video element. | [optional] 
**library_section_id** | **str** | Watchlist section identifier observed as a JSON string; distinct from numeric PMS library section IDs. | [optional] 
**library_section_title** | **str** | Watchlist section title returned by Discover. | [optional] 

## Example

```python
from openplexapi.models.watchlist_response_media_container import WatchlistResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of WatchlistResponseMediaContainer from a JSON string
watchlist_response_media_container_instance = WatchlistResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(WatchlistResponseMediaContainer.to_json())

# convert the object into a dict
watchlist_response_media_container_dict = watchlist_response_media_container_instance.to_dict()
# create an instance of WatchlistResponseMediaContainer from a dict
watchlist_response_media_container_from_dict = WatchlistResponseMediaContainer.from_dict(watchlist_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


