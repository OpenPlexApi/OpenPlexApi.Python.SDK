# WatchlistMutationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**PlexMediaContainer**](PlexMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.watchlist_mutation_response import WatchlistMutationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of WatchlistMutationResponse from a JSON string
watchlist_mutation_response_instance = WatchlistMutationResponse.from_json(json)
# print the JSON string representation of the object
print(WatchlistMutationResponse.to_json())

# convert the object into a dict
watchlist_mutation_response_dict = watchlist_mutation_response_instance.to_dict()
# create an instance of WatchlistMutationResponse from a dict
watchlist_mutation_response_from_dict = WatchlistMutationResponse.from_dict(watchlist_mutation_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


