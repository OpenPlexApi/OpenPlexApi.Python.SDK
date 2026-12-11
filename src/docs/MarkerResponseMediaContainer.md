# MarkerResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**title** | **str** |  | [optional] 
**type** | [**MarkerType**](MarkerType.md) |  | [optional] 
**color** | **str** |  | [optional] 
**end_time_offset** | **int** |  | [optional] 
**id** | **int** |  | [optional] 
**start_time_offset** | **int** |  | [optional] 
**final** | **bool** | Whether the credits marker runs to the end of the item, when reported. | [optional] 

## Example

```python
from openplexapi.models.marker_response_media_container import MarkerResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of MarkerResponseMediaContainer from a JSON string
marker_response_media_container_instance = MarkerResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(MarkerResponseMediaContainer.to_json())

# convert the object into a dict
marker_response_media_container_dict = marker_response_media_container_instance.to_dict()
# create an instance of MarkerResponseMediaContainer from a dict
marker_response_media_container_from_dict = MarkerResponseMediaContainer.from_dict(marker_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


