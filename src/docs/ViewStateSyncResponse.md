# ViewStateSyncResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**consent** | **bool** | Whether the account consents to syncing watch state and ratings. | [optional] 
**updated_at** | **datetime** | When the consent setting was last updated. | [optional] 
**deletion_requested_at** | **datetime** | When deletion of synced view state was requested, or null when no request is recorded. | [optional] 

## Example

```python
from openplexapi.models.view_state_sync_response import ViewStateSyncResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ViewStateSyncResponse from a JSON string
view_state_sync_response_instance = ViewStateSyncResponse.from_json(json)
# print the JSON string representation of the object
print(ViewStateSyncResponse.to_json())

# convert the object into a dict
view_state_sync_response_dict = view_state_sync_response_instance.to_dict()
# create an instance of ViewStateSyncResponse from a dict
view_state_sync_response_from_dict = ViewStateSyncResponse.from_dict(view_state_sync_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


