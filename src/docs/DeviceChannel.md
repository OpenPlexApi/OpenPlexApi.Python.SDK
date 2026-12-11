# DeviceChannel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**drm** | **bool** | Indicates the channel is DRMed and thus may not be playable | [optional] 
**favorite** | **bool** |  | [optional] 
**hd** | **bool** |  | [optional] 
**identifier** | **str** |  | [optional] 
**key** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**signal_quality** | **int** |  | [optional] 
**signal_strength** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.device_channel import DeviceChannel

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceChannel from a JSON string
device_channel_instance = DeviceChannel.from_json(json)
# print the JSON string representation of the object
print(DeviceChannel.to_json())

# convert the object into a dict
device_channel_dict = device_channel_instance.to_dict()
# create an instance of DeviceChannel from a dict
device_channel_from_dict = DeviceChannel.from_dict(device_channel_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


