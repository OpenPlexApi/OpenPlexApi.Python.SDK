# Device


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Display title for the device. | [optional] 
**channel_mapping** | [**List[ChannelMapping]**](ChannelMapping.md) |  | [optional] 
**device_identifier** | **str** | Distinct hardware identifier for the device. | [optional] 
**enabled** | **bool** | Whether the device is enabled. | [optional] 
**id** | **int** | Unique device ID. | [optional] 
**key** | **str** |  | [optional] 
**last_seen_at** | **int** |  | [optional] 
**lineup** | **str** | EPG lineup association. | [optional] 
**lineup_type** | **str** | Type of EPG lineup. | [optional] 
**make** | **str** |  | [optional] 
**model** | **str** |  | [optional] 
**model_number** | **str** |  | [optional] 
**name** | **str** | Human-readable device name. | [optional] 
**protocol** | **str** |  | [optional] 
**sources** | **str** |  | [optional] 
**state** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**thumb** | **str** | URL to the device thumbnail image. | [optional] 
**thumb_version** | **int** | Version of the device thumbnail. | [optional] 
**tuners** | **str** |  | [optional] 
**uri** | **str** |  | [optional] 
**uuid** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.device import Device

# TODO update the JSON string below
json = "{}"
# create an instance of Device from a JSON string
device_instance = Device.from_json(json)
# print the JSON string representation of the object
print(Device.to_json())

# convert the object into a dict
device_dict = device_instance.to_dict()
# create an instance of Device from a dict
device_from_dict = Device.from_dict(device_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


