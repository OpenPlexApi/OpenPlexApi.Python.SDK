# ActivityListResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**activity** | [**List[Activity]**](Activity.md) |  | [optional] 

## Example

```python
from openplexapi.models.activity_list_response_media_container import ActivityListResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of ActivityListResponseMediaContainer from a JSON string
activity_list_response_media_container_instance = ActivityListResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(ActivityListResponseMediaContainer.to_json())

# convert the object into a dict
activity_list_response_media_container_dict = activity_list_response_media_container_instance.to_dict()
# create an instance of ActivityListResponseMediaContainer from a dict
activity_list_response_media_container_from_dict = ActivityListResponseMediaContainer.from_dict(activity_list_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


