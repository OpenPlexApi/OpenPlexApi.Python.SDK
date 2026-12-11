# Filter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title for the filter. | [optional] 
**type** | **str** |  | [optional] 
**art** | **str** |  | [optional] 
**content** | **bool** |  | [optional] 
**filter** | **str** | This represents the filter name used for the filter, which can be used to construct complex media queries with. | [optional] 
**has_prefs** | **bool** |  | [optional] 
**has_store_services** | **bool** |  | [optional] 
**hub_key** | **str** |  | [optional] 
**identifier** | **str** |  | [optional] 
**key** | **str** | This provides the endpoint where the possible range of values for the filter can be retrieved. | [optional] 
**last_accessed_at** | **int** |  | [optional] 
**pivot** | [**List[DirectoryPivot]**](DirectoryPivot.md) |  | [optional] 
**share** | **int** |  | [optional] 
**thumb** | **str** |  | [optional] 
**title_bar** | **str** |  | [optional] 
**filter_type** | **str** | This is either &#x60;string&#x60;, &#x60;integer&#x60;, or &#x60;boolean&#x60;, and describes the type of values used for the filter. | [optional] 

## Example

```python
from openplexapi.models.filter import Filter

# TODO update the JSON string below
json = "{}"
# create an instance of Filter from a JSON string
filter_instance = Filter.from_json(json)
# print the JSON string representation of the object
print(Filter.to_json())

# convert the object into a dict
filter_dict = filter_instance.to_dict()
# create an instance of Filter from a dict
filter_from_dict = Filter.from_dict(filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


