# DownloadQueue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**item_count** | **int** |  | [optional] 
**status** | [**QueueStatus**](QueueStatus.md) |  | [optional] 

## Example

```python
from openplexapi.models.download_queue import DownloadQueue

# TODO update the JSON string below
json = "{}"
# create an instance of DownloadQueue from a JSON string
download_queue_instance = DownloadQueue.from_json(json)
# print the JSON string representation of the object
print(DownloadQueue.to_json())

# convert the object into a dict
download_queue_dict = download_queue_instance.to_dict()
# create an instance of DownloadQueue from a dict
download_queue_from_dict = DownloadQueue.from_dict(download_queue_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


