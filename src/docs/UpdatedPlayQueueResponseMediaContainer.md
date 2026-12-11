# UpdatedPlayQueueResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**play_queue_id** | **int** | The ID of the play queue, which is used in subsequent requests. | [optional] 
**play_queue_last_added_item_id** | **int** |  | [optional] 
**play_queue_selected_item_id** | **int** | The queue item ID of the currently selected  item. | [optional] 
**play_queue_selected_item_offset** | **int** | The offset of the selected item in the play queue, from the beginning of the queue. | [optional] 
**play_queue_selected_metadata_item_id** | **int** | The metadata item ID of the currently selected item (matches &#x60;ratingKey&#x60; attribute in metadata item if the media provider is a library). | [optional] 
**play_queue_shuffled** | **bool** | Whether or not the queue is shuffled. | [optional] 
**play_queue_source_uri** | **str** | The original URI used to create the play queue. | [optional] 
**play_queue_total_count** | **int** | The total number of items in the play queue. | [optional] 
**play_queue_version** | **int** | Queue revision used to detect structural changes. It is not a revision of every playback-state update; PMS 1.43.4.10903 timeline observations changed the selected occurrence and offset without advancing this value. | [optional] 
**metadata** | [**List[PlayQueueItem]**](PlayQueueItem.md) |  | [optional] 

## Example

```python
from openplexapi.models.updated_play_queue_response_media_container import UpdatedPlayQueueResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of UpdatedPlayQueueResponseMediaContainer from a JSON string
updated_play_queue_response_media_container_instance = UpdatedPlayQueueResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(UpdatedPlayQueueResponseMediaContainer.to_json())

# convert the object into a dict
updated_play_queue_response_media_container_dict = updated_play_queue_response_media_container_instance.to_dict()
# create an instance of UpdatedPlayQueueResponseMediaContainer from a dict
updated_play_queue_response_media_container_from_dict = UpdatedPlayQueueResponseMediaContainer.from_dict(updated_play_queue_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


