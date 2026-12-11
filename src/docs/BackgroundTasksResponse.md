# BackgroundTasksResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**BackgroundTasksResponseMediaContainer**](BackgroundTasksResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.background_tasks_response import BackgroundTasksResponse

# TODO update the JSON string below
json = "{}"
# create an instance of BackgroundTasksResponse from a JSON string
background_tasks_response_instance = BackgroundTasksResponse.from_json(json)
# print the JSON string representation of the object
print(BackgroundTasksResponse.to_json())

# convert the object into a dict
background_tasks_response_dict = background_tasks_response_instance.to_dict()
# create an instance of BackgroundTasksResponse from a dict
background_tasks_response_from_dict = BackgroundTasksResponse.from_dict(background_tasks_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


