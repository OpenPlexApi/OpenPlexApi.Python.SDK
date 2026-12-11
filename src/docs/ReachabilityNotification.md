# ReachabilityNotification

Server reachability status change notification

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.reachability_notification import ReachabilityNotification

# TODO update the JSON string below
json = "{}"
# create an instance of ReachabilityNotification from a JSON string
reachability_notification_instance = ReachabilityNotification.from_json(json)
# print the JSON string representation of the object
print(ReachabilityNotification.to_json())

# convert the object into a dict
reachability_notification_dict = reachability_notification_instance.to_dict()
# create an instance of ReachabilityNotification from a dict
reachability_notification_from_dict = ReachabilityNotification.from_dict(reachability_notification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


