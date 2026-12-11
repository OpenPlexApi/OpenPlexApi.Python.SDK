# ActivePlaybackSessionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ActivePlaybackSessionResponseMediaContainer**](ActivePlaybackSessionResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.active_playback_session_response import ActivePlaybackSessionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ActivePlaybackSessionResponse from a JSON string
active_playback_session_response_instance = ActivePlaybackSessionResponse.from_json(json)
# print the JSON string representation of the object
print(ActivePlaybackSessionResponse.to_json())

# convert the object into a dict
active_playback_session_response_dict = active_playback_session_response_instance.to_dict()
# create an instance of ActivePlaybackSessionResponse from a dict
active_playback_session_response_from_dict = ActivePlaybackSessionResponse.from_dict(active_playback_session_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


