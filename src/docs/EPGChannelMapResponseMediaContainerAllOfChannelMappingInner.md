# EPGChannelMapResponseMediaContainerAllOfChannelMappingInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel_key** | **str** | Key identifying a television channel. | [optional] 
**device_identifier** | **str** | Channel description provided by the device. | [optional] 
**favorite** | **bool** | Whether the channel is marked as a favorite. | [optional] 
**lineup_identifier** | **str** | Identifier for a television channel in an EPG lineup. | [optional] 

## Example

```python
from openplexapi.models.epg_channel_map_response_media_container_all_of_channel_mapping_inner import EPGChannelMapResponseMediaContainerAllOfChannelMappingInner

# TODO update the JSON string below
json = "{}"
# create an instance of EPGChannelMapResponseMediaContainerAllOfChannelMappingInner from a JSON string
epg_channel_map_response_media_container_all_of_channel_mapping_inner_instance = EPGChannelMapResponseMediaContainerAllOfChannelMappingInner.from_json(json)
# print the JSON string representation of the object
print(EPGChannelMapResponseMediaContainerAllOfChannelMappingInner.to_json())

# convert the object into a dict
epg_channel_map_response_media_container_all_of_channel_mapping_inner_dict = epg_channel_map_response_media_container_all_of_channel_mapping_inner_instance.to_dict()
# create an instance of EPGChannelMapResponseMediaContainerAllOfChannelMappingInner from a dict
epg_channel_map_response_media_container_all_of_channel_mapping_inner_from_dict = EPGChannelMapResponseMediaContainerAllOfChannelMappingInner.from_dict(epg_channel_map_response_media_container_all_of_channel_mapping_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


