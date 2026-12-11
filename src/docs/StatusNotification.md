# StatusNotification

Server status notification (e.g. library scan complete)

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.status_notification import StatusNotification

# TODO update the JSON string below
json = "{}"
# create an instance of StatusNotification from a JSON string
status_notification_instance = StatusNotification.from_json(json)
# print the JSON string representation of the object
print(StatusNotification.to_json())

# convert the object into a dict
status_notification_dict = status_notification_instance.to_dict()
# create an instance of StatusNotification from a dict
status_notification_from_dict = StatusNotification.from_dict(status_notification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


