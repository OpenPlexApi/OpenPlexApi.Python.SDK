# DiscoverSearchMetadata

Search-result metadata. The pinned JSON consumer distinguishes movie and show by type; additional fields are retained without imposing PMS projection constraints.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Metadata kind. The pinned consumer handles movie and show; these are not an exhaustive enum. | [optional] 
**title** | **str** | Display title in Discover search JSON. | [optional] 
**rating_key** | **str** | Discover metadata identifier, observed as a JSON string. | [optional] 
**guid** | **str** | Metadata GUID returned by Discover search. | [optional] 
**genre** | [**List[DiscoverSearchGenre]**](DiscoverSearchGenre.md) |  | [optional] 

## Example

```python
from openplexapi.models.discover_search_metadata import DiscoverSearchMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverSearchMetadata from a JSON string
discover_search_metadata_instance = DiscoverSearchMetadata.from_json(json)
# print the JSON string representation of the object
print(DiscoverSearchMetadata.to_json())

# convert the object into a dict
discover_search_metadata_dict = discover_search_metadata_instance.to_dict()
# create an instance of DiscoverSearchMetadata from a dict
discover_search_metadata_from_dict = DiscoverSearchMetadata.from_dict(discover_search_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


