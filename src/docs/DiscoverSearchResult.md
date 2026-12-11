# DiscoverSearchResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metadata** | [**DiscoverSearchMetadata**](DiscoverSearchMetadata.md) |  | [optional] 
**score** | **float** | Search result score; no range is inferred from the retained observation. | [optional] 

## Example

```python
from openplexapi.models.discover_search_result import DiscoverSearchResult

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverSearchResult from a JSON string
discover_search_result_instance = DiscoverSearchResult.from_json(json)
# print the JSON string representation of the object
print(DiscoverSearchResult.to_json())

# convert the object into a dict
discover_search_result_dict = discover_search_result_instance.to_dict()
# create an instance of DiscoverSearchResult from a dict
discover_search_result_from_dict = DiscoverSearchResult.from_dict(discover_search_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


