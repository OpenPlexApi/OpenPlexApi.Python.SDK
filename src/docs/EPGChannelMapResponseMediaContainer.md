# EPGChannelMapResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**channel_mapping** | [**List[EPGChannelMapResponseMediaContainerAllOfChannelMappingInner]**](EPGChannelMapResponseMediaContainerAllOfChannelMappingInner.md) |  | [optional] 

## Example

```python
from openplexapi.models.epg_channel_map_response_media_container import EPGChannelMapResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of EPGChannelMapResponseMediaContainer from a JSON string
epg_channel_map_response_media_container_instance = EPGChannelMapResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(EPGChannelMapResponseMediaContainer.to_json())

# convert the object into a dict
epg_channel_map_response_media_container_dict = epg_channel_map_response_media_container_instance.to_dict()
# create an instance of EPGChannelMapResponseMediaContainer from a dict
epg_channel_map_response_media_container_from_dict = EPGChannelMapResponseMediaContainer.from_dict(epg_channel_map_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


