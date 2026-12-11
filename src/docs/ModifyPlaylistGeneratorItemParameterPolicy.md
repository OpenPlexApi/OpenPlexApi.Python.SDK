# ModifyPlaylistGeneratorItemParameterPolicy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**scope** | **str** |  | [optional] 
**unwatched** | [**BoolInt**](BoolInt.md) |  | [optional] [default to BoolInt.NUMBER_False]
**value** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.modify_playlist_generator_item_parameter_policy import ModifyPlaylistGeneratorItemParameterPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of ModifyPlaylistGeneratorItemParameterPolicy from a JSON string
modify_playlist_generator_item_parameter_policy_instance = ModifyPlaylistGeneratorItemParameterPolicy.from_json(json)
# print the JSON string representation of the object
print(ModifyPlaylistGeneratorItemParameterPolicy.to_json())

# convert the object into a dict
modify_playlist_generator_item_parameter_policy_dict = modify_playlist_generator_item_parameter_policy_instance.to_dict()
# create an instance of ModifyPlaylistGeneratorItemParameterPolicy from a dict
modify_playlist_generator_item_parameter_policy_from_dict = ModifyPlaylistGeneratorItemParameterPolicy.from_dict(modify_playlist_generator_item_parameter_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


