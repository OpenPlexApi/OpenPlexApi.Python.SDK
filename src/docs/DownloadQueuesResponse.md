# DownloadQueuesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**DownloadQueuesResponseMediaContainer**](DownloadQueuesResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.download_queues_response import DownloadQueuesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DownloadQueuesResponse from a JSON string
download_queues_response_instance = DownloadQueuesResponse.from_json(json)
# print the JSON string representation of the object
print(DownloadQueuesResponse.to_json())

# convert the object into a dict
download_queues_response_dict = download_queues_response_instance.to_dict()
# create an instance of DownloadQueuesResponse from a dict
download_queues_response_from_dict = DownloadQueuesResponse.from_dict(download_queues_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


