# PlaybackHistoryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**PlaybackHistoryResponseMediaContainer**](PlaybackHistoryResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.playback_history_response import PlaybackHistoryResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlaybackHistoryResponse from a JSON string
playback_history_response_instance = PlaybackHistoryResponse.from_json(json)
# print the JSON string representation of the object
print(PlaybackHistoryResponse.to_json())

# convert the object into a dict
playback_history_response_dict = playback_history_response_instance.to_dict()
# create an instance of PlaybackHistoryResponse from a dict
playback_history_response_from_dict = PlaybackHistoryResponse.from_dict(playback_history_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


