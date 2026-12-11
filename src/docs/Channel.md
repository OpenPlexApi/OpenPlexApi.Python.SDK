# Channel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Display title of a television channel. | [optional] 
**call_sign** | **str** |  | [optional] 
**channel_vcn** | **str** |  | [optional] 
**drm** | **bool** | Whether the channel requires DRM. | [optional] 
**favorite** | **bool** | Whether the channel is marked as a favorite. | [optional] 
**hd** | **bool** |  | [optional] 
**identifier** | **str** |  | [optional] 
**key** | **str** | Key identifying a television channel. | [optional] 
**language** | **str** |  | [optional] 
**signal_quality** | **int** | Signal quality percentage (0-100). | [optional] 
**signal_strength** | **int** | Signal strength percentage (0-100). | [optional] 
**thumb** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.channel import Channel

# TODO update the JSON string below
json = "{}"
# create an instance of Channel from a JSON string
channel_instance = Channel.from_json(json)
# print the JSON string representation of the object
print(Channel.to_json())

# convert the object into a dict
channel_dict = channel_instance.to_dict()
# create an instance of Channel from a dict
channel_from_dict = Channel.from_dict(channel_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


