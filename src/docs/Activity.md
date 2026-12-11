# Activity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | A user-friendly title for this activity | [optional] 
**type** | **str** | The type of activity | [optional] 
**cancellable** | **bool** | Indicates whether this activity can be cancelled | [optional] 
**context** | **Dict[str, object]** | An object with additional values | [optional] 
**progress** | **float** | A progress percentage.  A value of -1 means the progress is indeterminate | [optional] 
**response** | **Dict[str, object]** | An object with the response to the async opperation | [optional] 
**subtitle** | **str** | A user-friendly sub-title for this activity | [optional] 
**user_id** | **int** | The user this activity belongs to | [optional] 
**uuid** | **str** | The ID of the activity | [optional] 

## Example

```python
from openplexapi.models.activity import Activity

# TODO update the JSON string below
json = "{}"
# create an instance of Activity from a JSON string
activity_instance = Activity.from_json(json)
# print the JSON string representation of the object
print(Activity.to_json())

# convert the object into a dict
activity_dict = activity_instance.to_dict()
# create an instance of Activity from a dict
activity_from_dict = Activity.from_dict(activity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


