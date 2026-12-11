# ButlerTasksResponseButlerTasks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**butler_task** | [**List[ButlerTask]**](ButlerTask.md) |  | [optional] 

## Example

```python
from openplexapi.models.butler_tasks_response_butler_tasks import ButlerTasksResponseButlerTasks

# TODO update the JSON string below
json = "{}"
# create an instance of ButlerTasksResponseButlerTasks from a JSON string
butler_tasks_response_butler_tasks_instance = ButlerTasksResponseButlerTasks.from_json(json)
# print the JSON string representation of the object
print(ButlerTasksResponseButlerTasks.to_json())

# convert the object into a dict
butler_tasks_response_butler_tasks_dict = butler_tasks_response_butler_tasks_instance.to_dict()
# create an instance of ButlerTasksResponseButlerTasks from a dict
butler_tasks_response_butler_tasks_from_dict = ButlerTasksResponseButlerTasks.from_dict(butler_tasks_response_butler_tasks_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


