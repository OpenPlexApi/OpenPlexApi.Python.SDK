# DownloadItemsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**download_queue_item** | [**List[DownloadQueueItem]**](DownloadQueueItem.md) |  | [optional] 

## Example

```python
from openplexapi.models.download_items_response_media_container import DownloadItemsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of DownloadItemsResponseMediaContainer from a JSON string
download_items_response_media_container_instance = DownloadItemsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(DownloadItemsResponseMediaContainer.to_json())

# convert the object into a dict
download_items_response_media_container_dict = download_items_response_media_container_instance.to_dict()
# create an instance of DownloadItemsResponseMediaContainer from a dict
download_items_response_media_container_from_dict = DownloadItemsResponseMediaContainer.from_dict(download_items_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


