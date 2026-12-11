# DownloadQueueItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**decision_result** | [**DecisionResult**](DecisionResult.md) |  | [optional] 
**error** | **str** | The error encountered in transcoding or decision | [optional] 
**id** | **int** |  | [optional] 
**key** | **str** |  | [optional] 
**queue_id** | **int** |  | [optional] 
**status** | [**ItemStatus**](ItemStatus.md) |  | [optional] 
**transcode** | **object** | The transcode session object which is not yet documented otherwise it&#39;d be a $ref here. | [optional] 
**transcode_session** | [**TranscodeSession**](TranscodeSession.md) |  | [optional] 

## Example

```python
from openplexapi.models.download_queue_item import DownloadQueueItem

# TODO update the JSON string below
json = "{}"
# create an instance of DownloadQueueItem from a JSON string
download_queue_item_instance = DownloadQueueItem.from_json(json)
# print the JSON string representation of the object
print(DownloadQueueItem.to_json())

# convert the object into a dict
download_queue_item_dict = download_queue_item_instance.to_dict()
# create an instance of DownloadQueueItem from a dict
download_queue_item_from_dict = DownloadQueueItem.from_dict(download_queue_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


