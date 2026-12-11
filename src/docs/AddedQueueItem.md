# AddedQueueItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | The queue item id that was added or the existing one if an item already exists in this queue with the same parameters | [optional] 
**key** | **str** | The key added to the queue | [optional] 

## Example

```python
from openplexapi.models.added_queue_item import AddedQueueItem

# TODO update the JSON string below
json = "{}"
# create an instance of AddedQueueItem from a JSON string
added_queue_item_instance = AddedQueueItem.from_json(json)
# print the JSON string representation of the object
print(AddedQueueItem.to_json())

# convert the object into a dict
added_queue_item_dict = added_queue_item_instance.to_dict()
# create an instance of AddedQueueItem from a dict
added_queue_item_from_dict = AddedQueueItem.from_dict(added_queue_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


