# ModifyPlaylistGeneratorItemParameter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | **int** |  | [optional] 
**location** | [**ModifyPlaylistGeneratorItemParameterLocation**](ModifyPlaylistGeneratorItemParameterLocation.md) |  | [optional] 
**location_id** | **int** |  | [optional] 
**policy** | [**ModifyPlaylistGeneratorItemParameterPolicy**](ModifyPlaylistGeneratorItemParameterPolicy.md) |  | [optional] 
**target** | **str** |  | [optional] 
**target_tag_id** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.modify_playlist_generator_item_parameter import ModifyPlaylistGeneratorItemParameter

# TODO update the JSON string below
json = "{}"
# create an instance of ModifyPlaylistGeneratorItemParameter from a JSON string
modify_playlist_generator_item_parameter_instance = ModifyPlaylistGeneratorItemParameter.from_json(json)
# print the JSON string representation of the object
print(ModifyPlaylistGeneratorItemParameter.to_json())

# convert the object into a dict
modify_playlist_generator_item_parameter_dict = modify_playlist_generator_item_parameter_instance.to_dict()
# create an instance of ModifyPlaylistGeneratorItemParameter from a dict
modify_playlist_generator_item_parameter_from_dict = ModifyPlaylistGeneratorItemParameter.from_dict(modify_playlist_generator_item_parameter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


