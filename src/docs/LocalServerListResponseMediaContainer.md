# LocalServerListResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**server** | [**List[LocalClient]**](LocalClient.md) |  | [optional] 

## Example

```python
from openplexapi.models.local_server_list_response_media_container import LocalServerListResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LocalServerListResponseMediaContainer from a JSON string
local_server_list_response_media_container_instance = LocalServerListResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LocalServerListResponseMediaContainer.to_json())

# convert the object into a dict
local_server_list_response_media_container_dict = local_server_list_response_media_container_instance.to_dict()
# create an instance of LocalServerListResponseMediaContainer from a dict
local_server_list_response_media_container_from_dict = LocalServerListResponseMediaContainer.from_dict(local_server_list_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


