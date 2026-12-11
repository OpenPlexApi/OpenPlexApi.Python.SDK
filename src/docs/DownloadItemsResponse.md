# DownloadItemsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**DownloadItemsResponseMediaContainer**](DownloadItemsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.download_items_response import DownloadItemsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DownloadItemsResponse from a JSON string
download_items_response_instance = DownloadItemsResponse.from_json(json)
# print the JSON string representation of the object
print(DownloadItemsResponse.to_json())

# convert the object into a dict
download_items_response_dict = download_items_response_instance.to_dict()
# create an instance of DownloadItemsResponse from a dict
download_items_response_from_dict = DownloadItemsResponse.from_dict(download_items_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


