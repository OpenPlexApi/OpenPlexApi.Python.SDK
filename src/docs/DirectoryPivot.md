# DirectoryPivot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**context** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**key** | **str** |  | [optional] 
**symbol** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.directory_pivot import DirectoryPivot

# TODO update the JSON string below
json = "{}"
# create an instance of DirectoryPivot from a JSON string
directory_pivot_instance = DirectoryPivot.from_json(json)
# print the JSON string representation of the object
print(DirectoryPivot.to_json())

# convert the object into a dict
directory_pivot_dict = directory_pivot_instance.to_dict()
# create an instance of DirectoryPivot from a dict
directory_pivot_from_dict = DirectoryPivot.from_dict(directory_pivot_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


