# EPGChannelMapResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**EPGChannelMapResponseMediaContainer**](EPGChannelMapResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.epg_channel_map_response import EPGChannelMapResponse

# TODO update the JSON string below
json = "{}"
# create an instance of EPGChannelMapResponse from a JSON string
epg_channel_map_response_instance = EPGChannelMapResponse.from_json(json)
# print the JSON string representation of the object
print(EPGChannelMapResponse.to_json())

# convert the object into a dict
epg_channel_map_response_dict = epg_channel_map_response_instance.to_dict()
# create an instance of EPGChannelMapResponse from a dict
epg_channel_map_response_from_dict = EPGChannelMapResponse.from_dict(epg_channel_map_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


