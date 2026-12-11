# ButlerTasksResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**butler_tasks** | [**ButlerTasksResponseButlerTasks**](ButlerTasksResponseButlerTasks.md) |  | [optional] 

## Example

```python
from openplexapi.models.butler_tasks_response import ButlerTasksResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ButlerTasksResponse from a JSON string
butler_tasks_response_instance = ButlerTasksResponse.from_json(json)
# print the JSON string representation of the object
print(ButlerTasksResponse.to_json())

# convert the object into a dict
butler_tasks_response_dict = butler_tasks_response_instance.to_dict()
# create an instance of ButlerTasksResponse from a dict
butler_tasks_response_from_dict = ButlerTasksResponse.from_dict(butler_tasks_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


