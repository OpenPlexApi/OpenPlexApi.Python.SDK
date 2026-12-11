# PlaylistGeneratorPolicy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**scope** | [**GeneratorPolicyScope**](GeneratorPolicyScope.md) |  | [optional] 
**unwatched** | **bool** | True if only unwatched items are optimized | [optional] 
**value** | **int** | If the scope is count, the number of items to optimize | [optional] 

## Example

```python
from openplexapi.models.playlist_generator_policy import PlaylistGeneratorPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorPolicy from a JSON string
playlist_generator_policy_instance = PlaylistGeneratorPolicy.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorPolicy.to_json())

# convert the object into a dict
playlist_generator_policy_dict = playlist_generator_policy_instance.to_dict()
# create an instance of PlaylistGeneratorPolicy from a dict
playlist_generator_policy_from_dict = PlaylistGeneratorPolicy.from_dict(playlist_generator_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


