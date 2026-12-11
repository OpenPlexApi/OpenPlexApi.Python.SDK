# DiscoverSearchResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**search_results** | [**List[DiscoverSearchGroup]**](DiscoverSearchGroup.md) |  | [optional] 
**size** | **int** | Size reported by the Discover search container or result group. | [optional] 
**suggested_terms** | **List[str]** |  | [optional] 

## Example

```python
from openplexapi.models.discover_search_response_media_container import DiscoverSearchResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverSearchResponseMediaContainer from a JSON string
discover_search_response_media_container_instance = DiscoverSearchResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(DiscoverSearchResponseMediaContainer.to_json())

# convert the object into a dict
discover_search_response_media_container_dict = discover_search_response_media_container_instance.to_dict()
# create an instance of DiscoverSearchResponseMediaContainer from a dict
discover_search_response_media_container_from_dict = DiscoverSearchResponseMediaContainer.from_dict(discover_search_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


