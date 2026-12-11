# DiscoverSearchGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Search result group identifier. The pinned consumer selects external; other groups are not excluded. | [optional] 
**search_result** | [**List[DiscoverSearchResult]**](DiscoverSearchResult.md) |  | [optional] 
**title** | **str** | Display title in Discover search JSON. | [optional] 
**size** | **int** | Size reported by the Discover search container or result group. | [optional] 

## Example

```python
from openplexapi.models.discover_search_group import DiscoverSearchGroup

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverSearchGroup from a JSON string
discover_search_group_instance = DiscoverSearchGroup.from_json(json)
# print the JSON string representation of the object
print(DiscoverSearchGroup.to_json())

# convert the object into a dict
discover_search_group_dict = discover_search_group_instance.to_dict()
# create an instance of DiscoverSearchGroup from a dict
discover_search_group_from_dict = DiscoverSearchGroup.from_dict(discover_search_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


