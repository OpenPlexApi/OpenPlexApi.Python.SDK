# AddedItemsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**added_queue_items** | [**List[AddedQueueItem]**](AddedQueueItem.md) |  | [optional] 

## Example

```python
from openplexapi.models.added_items_response_media_container import AddedItemsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of AddedItemsResponseMediaContainer from a JSON string
added_items_response_media_container_instance = AddedItemsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(AddedItemsResponseMediaContainer.to_json())

# convert the object into a dict
added_items_response_media_container_dict = added_items_response_media_container_instance.to_dict()
# create an instance of AddedItemsResponseMediaContainer from a dict
added_items_response_media_container_from_dict = AddedItemsResponseMediaContainer.from_dict(added_items_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


