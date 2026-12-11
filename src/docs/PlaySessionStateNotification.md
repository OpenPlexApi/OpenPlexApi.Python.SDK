# PlaySessionStateNotification

Real-time playback state change notification

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**controllable** | **str** |  | [optional] 
**guid** | **str** |  | [optional] 
**key** | **str** |  | [optional] 
**play_queue_id** | **int** |  | [optional] 
**play_queue_item_id** | **int** |  | [optional] 
**rating_key** | **str** |  | [optional] 
**session_key** | **str** |  | [optional] 
**state** | [**PlaySessionState**](PlaySessionState.md) |  | [optional] 
**transcode_session** | **str** |  | [optional] 
**url** | **str** |  | [optional] 
**view_offset** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.play_session_state_notification import PlaySessionStateNotification

# TODO update the JSON string below
json = "{}"
# create an instance of PlaySessionStateNotification from a JSON string
play_session_state_notification_instance = PlaySessionStateNotification.from_json(json)
# print the JSON string representation of the object
print(PlaySessionStateNotification.to_json())

# convert the object into a dict
play_session_state_notification_dict = play_session_state_notification_instance.to_dict()
# create an instance of PlaySessionStateNotification from a dict
play_session_state_notification_from_dict = PlaySessionStateNotification.from_dict(play_session_state_notification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


