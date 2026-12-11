# PlaylistGeneratorStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items_complete_count** | **int** |  | [optional] 
**items_count** | **int** |  | [optional] 
**items_successful_count** | **int** |  | [optional] 
**state** | [**GeneratorStatusState**](GeneratorStatusState.md) |  | [optional] 
**total_size** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.playlist_generator_status import PlaylistGeneratorStatus

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorStatus from a JSON string
playlist_generator_status_instance = PlaylistGeneratorStatus.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorStatus.to_json())

# convert the object into a dict
playlist_generator_status_dict = playlist_generator_status_instance.to_dict()
# create an instance of PlaylistGeneratorStatus from a dict
playlist_generator_status_from_dict = PlaylistGeneratorStatus.from_dict(playlist_generator_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


