# ClientListResponseMediaContainer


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
from openplexapi.models.client_list_response_media_container import ClientListResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of ClientListResponseMediaContainer from a JSON string
client_list_response_media_container_instance = ClientListResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(ClientListResponseMediaContainer.to_json())

# convert the object into a dict
client_list_response_media_container_dict = client_list_response_media_container_instance.to_dict()
# create an instance of ClientListResponseMediaContainer from a dict
client_list_response_media_container_from_dict = ClientListResponseMediaContainer.from_dict(client_list_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


