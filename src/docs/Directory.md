# Directory


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The display title of this navigation entry. | [optional] 
**type** | **str** |  | [optional] 
**art** | **str** |  | [optional] 
**content** | **bool** |  | [optional] 
**filter** | **str** |  | [optional] 
**has_prefs** | **bool** |  | [optional] 
**has_store_services** | **bool** |  | [optional] 
**hub_key** | **str** |  | [optional] 
**identifier** | **str** |  | [optional] 
**key** | **str** | The key for this navigation entry. | [optional] 
**last_accessed_at** | **int** |  | [optional] 
**pivot** | [**List[DirectoryPivot]**](DirectoryPivot.md) |  | [optional] 
**share** | **int** |  | [optional] 
**thumb** | **str** |  | [optional] 
**title_bar** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.directory import Directory

# TODO update the JSON string below
json = "{}"
# create an instance of Directory from a JSON string
directory_instance = Directory.from_json(json)
# print the JSON string representation of the object
print(Directory.to_json())

# convert the object into a dict
directory_dict = directory_instance.to_dict()
# create an instance of Directory from a dict
directory_from_dict = Directory.from_dict(directory_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


