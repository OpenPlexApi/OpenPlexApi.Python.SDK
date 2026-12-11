# DiscoverSearchGenre


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Genre identifier observed as a JSON string in Discover search; distinct from PMS numeric tag identifiers. | [optional] 
**tag** | **str** | Genre label returned by Discover search. | [optional] 

## Example

```python
from openplexapi.models.discover_search_genre import DiscoverSearchGenre

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverSearchGenre from a JSON string
discover_search_genre_instance = DiscoverSearchGenre.from_json(json)
# print the JSON string representation of the object
print(DiscoverSearchGenre.to_json())

# convert the object into a dict
discover_search_genre_dict = discover_search_genre_instance.to_dict()
# create an instance of DiscoverSearchGenre from a dict
discover_search_genre_from_dict = DiscoverSearchGenre.from_dict(discover_search_genre_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


