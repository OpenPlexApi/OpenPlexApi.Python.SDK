# DiscoverSearchResponse

JSON search envelope consumed by Python PlexAPI MyPlexAccount.searchDiscover at revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd. Other provider groups and metadata properties may be returned.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**DiscoverSearchResponseMediaContainer**](DiscoverSearchResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.discover_search_response import DiscoverSearchResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverSearchResponse from a JSON string
discover_search_response_instance = DiscoverSearchResponse.from_json(json)
# print the JSON string representation of the object
print(DiscoverSearchResponse.to_json())

# convert the object into a dict
discover_search_response_dict = discover_search_response_instance.to_dict()
# create an instance of DiscoverSearchResponse from a dict
discover_search_response_from_dict = DiscoverSearchResponse.from_dict(discover_search_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


