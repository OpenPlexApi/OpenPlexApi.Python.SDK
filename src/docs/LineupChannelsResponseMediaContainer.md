# LineupChannelsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**lineup** | [**List[LineupChannelsResponseMediaContainerAllOfLineupInner]**](LineupChannelsResponseMediaContainerAllOfLineupInner.md) |  | [optional] 

## Example

```python
from openplexapi.models.lineup_channels_response_media_container import LineupChannelsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LineupChannelsResponseMediaContainer from a JSON string
lineup_channels_response_media_container_instance = LineupChannelsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LineupChannelsResponseMediaContainer.to_json())

# convert the object into a dict
lineup_channels_response_media_container_dict = lineup_channels_response_media_container_instance.to_dict()
# create an instance of LineupChannelsResponseMediaContainer from a dict
lineup_channels_response_media_container_from_dict = LineupChannelsResponseMediaContainer.from_dict(lineup_channels_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


