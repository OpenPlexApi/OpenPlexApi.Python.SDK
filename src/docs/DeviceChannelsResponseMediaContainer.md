# DeviceChannelsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**device_channel** | [**List[DeviceChannel]**](DeviceChannel.md) |  | [optional] 

## Example

```python
from openplexapi.models.device_channels_response_media_container import DeviceChannelsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceChannelsResponseMediaContainer from a JSON string
device_channels_response_media_container_instance = DeviceChannelsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(DeviceChannelsResponseMediaContainer.to_json())

# convert the object into a dict
device_channels_response_media_container_dict = device_channels_response_media_container_instance.to_dict()
# create an instance of DeviceChannelsResponseMediaContainer from a dict
device_channels_response_media_container_from_dict = DeviceChannelsResponseMediaContainer.from_dict(device_channels_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


