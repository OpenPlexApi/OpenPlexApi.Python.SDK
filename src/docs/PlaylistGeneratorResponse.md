# PlaylistGeneratorResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**PlaylistGeneratorResponseMediaContainer**](PlaylistGeneratorResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.playlist_generator_response import PlaylistGeneratorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorResponse from a JSON string
playlist_generator_response_instance = PlaylistGeneratorResponse.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorResponse.to_json())

# convert the object into a dict
playlist_generator_response_dict = playlist_generator_response_instance.to_dict()
# create an instance of PlaylistGeneratorResponse from a dict
playlist_generator_response_from_dict = PlaylistGeneratorResponse.from_dict(playlist_generator_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


