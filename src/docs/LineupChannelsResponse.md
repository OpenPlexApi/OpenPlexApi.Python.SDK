# LineupChannelsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LineupChannelsResponseMediaContainer**](LineupChannelsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.lineup_channels_response import LineupChannelsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LineupChannelsResponse from a JSON string
lineup_channels_response_instance = LineupChannelsResponse.from_json(json)
# print the JSON string representation of the object
print(LineupChannelsResponse.to_json())

# convert the object into a dict
lineup_channels_response_dict = lineup_channels_response_instance.to_dict()
# create an instance of LineupChannelsResponse from a dict
lineup_channels_response_from_dict = LineupChannelsResponse.from_dict(lineup_channels_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


