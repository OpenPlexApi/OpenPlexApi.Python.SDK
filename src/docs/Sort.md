# Sort


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of the field. | [optional] 
**type** | **str** |  | [optional] 
**art** | **str** |  | [optional] 
**content** | **bool** |  | [optional] 
**filter** | **str** |  | [optional] 
**has_prefs** | **bool** |  | [optional] 
**has_store_services** | **bool** |  | [optional] 
**hub_key** | **str** |  | [optional] 
**identifier** | **str** |  | [optional] 
**key** | **str** | The key to use in the sort field to make items sort by this item | [optional] 
**last_accessed_at** | **int** |  | [optional] 
**pivot** | [**List[DirectoryPivot]**](DirectoryPivot.md) |  | [optional] 
**share** | **int** |  | [optional] 
**thumb** | **str** |  | [optional] 
**title_bar** | **str** |  | [optional] 
**default** | [**SortDefault**](SortDefault.md) | If present, this sort is the default and in this direction | [optional] 
**default_direction** | [**SortDefaultDirection**](SortDefaultDirection.md) | This default diction of this sort | [optional] 
**desc_key** | **str** | The key for sorting this field in reverse order | [optional] 
**first_character_key** | **str** | The key to use to get items sorted by this field and indexed by the first character | [optional] 

## Example

```python
from openplexapi.models.sort import Sort

# TODO update the JSON string below
json = "{}"
# create an instance of Sort from a JSON string
sort_instance = Sort.from_json(json)
# print the JSON string representation of the object
print(Sort.to_json())

# convert the object into a dict
sort_dict = sort_instance.to_dict()
# create an instance of Sort from a dict
sort_from_dict = Sort.from_dict(sort_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


