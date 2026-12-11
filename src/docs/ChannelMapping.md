# ChannelMapping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel_key** | **str** |  | [optional] 
**device_identifier** | **str** |  | [optional] 
**enabled** | **str** |  | [optional] 
**lineup_identifier** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.channel_mapping import ChannelMapping

# TODO update the JSON string below
json = "{}"
# create an instance of ChannelMapping from a JSON string
channel_mapping_instance = ChannelMapping.from_json(json)
# print the JSON string representation of the object
print(ChannelMapping.to_json())

# convert the object into a dict
channel_mapping_dict = channel_mapping_instance.to_dict()
# create an instance of ChannelMapping from a dict
channel_mapping_from_dict = ChannelMapping.from_dict(channel_mapping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


