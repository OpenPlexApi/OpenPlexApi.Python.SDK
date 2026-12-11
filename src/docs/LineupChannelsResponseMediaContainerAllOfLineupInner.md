# LineupChannelsResponseMediaContainerAllOfLineupInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | **str** | The type of this object (&#x60;lineup&#x60; in this case) | [optional] 
**identifier** | **str** | Lineup identifier. | [optional] 
**key** | **str** | API key for this lineup. | [optional] 
**lineup_type** | [**ServerLineupLineupType**](ServerLineupLineupType.md) |  | [optional] 
**location** | **str** |  | [optional] 
**uuid** | **str** | The uuid of this lineup | [optional] 
**channel** | [**List[Channel]**](Channel.md) |  | [optional] 

## Example

```python
from openplexapi.models.lineup_channels_response_media_container_all_of_lineup_inner import LineupChannelsResponseMediaContainerAllOfLineupInner

# TODO update the JSON string below
json = "{}"
# create an instance of LineupChannelsResponseMediaContainerAllOfLineupInner from a JSON string
lineup_channels_response_media_container_all_of_lineup_inner_instance = LineupChannelsResponseMediaContainerAllOfLineupInner.from_json(json)
# print the JSON string representation of the object
print(LineupChannelsResponseMediaContainerAllOfLineupInner.to_json())

# convert the object into a dict
lineup_channels_response_media_container_all_of_lineup_inner_dict = lineup_channels_response_media_container_all_of_lineup_inner_instance.to_dict()
# create an instance of LineupChannelsResponseMediaContainerAllOfLineupInner from a dict
lineup_channels_response_media_container_all_of_lineup_inner_from_dict = LineupChannelsResponseMediaContainerAllOfLineupInner.from_dict(lineup_channels_response_media_container_all_of_lineup_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


