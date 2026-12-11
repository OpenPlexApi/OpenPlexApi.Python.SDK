# NotificationContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The notification type | [optional] 
**play_session_state_notification** | [**List[PlaySessionStateNotification]**](PlaySessionStateNotification.md) |  | [optional] 
**reachability_notification** | [**List[ReachabilityNotification]**](ReachabilityNotification.md) |  | [optional] 
**size** | **int** | Number of notifications | [optional] 
**status_notification** | [**List[StatusNotification]**](StatusNotification.md) |  | [optional] 
**timeline_entry** | [**List[TimelineEntry]**](TimelineEntry.md) |  | [optional] 

## Example

```python
from openplexapi.models.notification_container import NotificationContainer

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationContainer from a JSON string
notification_container_instance = NotificationContainer.from_json(json)
# print the JSON string representation of the object
print(NotificationContainer.to_json())

# convert the object into a dict
notification_container_dict = notification_container_instance.to_dict()
# create an instance of NotificationContainer from a dict
notification_container_from_dict = NotificationContainer.from_dict(notification_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


