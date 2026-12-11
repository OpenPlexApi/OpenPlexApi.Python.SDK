# ButlerTask


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | A user-friendly title of the task | [optional] 
**description** | **str** | A user-friendly description of the task | [optional] 
**enabled** | **bool** | Whether this task is enabled or not | [optional] 
**interval** | **int** | The interval (in days) of when this task is run.  A value of 1 is run every day, 7 is every week, etc. | [optional] 
**name** | **str** | The name of the task | [optional] 
**schedule_randomized** | **bool** | Indicates whether the timing of the task is randomized within the butler interval | [optional] 

## Example

```python
from openplexapi.models.butler_task import ButlerTask

# TODO update the JSON string below
json = "{}"
# create an instance of ButlerTask from a JSON string
butler_task_instance = ButlerTask.from_json(json)
# print the JSON string representation of the object
print(ButlerTask.to_json())

# convert the object into a dict
butler_task_dict = butler_task_instance.to_dict()
# create an instance of ButlerTask from a dict
butler_task_from_dict = ButlerTask.from_dict(butler_task_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


