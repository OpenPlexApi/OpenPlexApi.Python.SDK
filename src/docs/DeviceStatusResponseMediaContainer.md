# DeviceStatusResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**message** | **str** |  | [optional] 
**status** | **int** | A status indicator. If present and non-zero, indicates an error. | [optional] 

## Example

```python
from openplexapi.models.device_status_response_media_container import DeviceStatusResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceStatusResponseMediaContainer from a JSON string
device_status_response_media_container_instance = DeviceStatusResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(DeviceStatusResponseMediaContainer.to_json())

# convert the object into a dict
device_status_response_media_container_dict = device_status_response_media_container_instance.to_dict()
# create an instance of DeviceStatusResponseMediaContainer from a dict
device_status_response_media_container_from_dict = DeviceStatusResponseMediaContainer.from_dict(device_status_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


