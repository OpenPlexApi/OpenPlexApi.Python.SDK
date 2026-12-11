# PlaylistGeneratorsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**PlaylistGeneratorsResponseMediaContainer**](PlaylistGeneratorsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.playlist_generators_response import PlaylistGeneratorsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorsResponse from a JSON string
playlist_generators_response_instance = PlaylistGeneratorsResponse.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorsResponse.to_json())

# convert the object into a dict
playlist_generators_response_dict = playlist_generators_response_instance.to_dict()
# create an instance of PlaylistGeneratorsResponse from a dict
playlist_generators_response_from_dict = PlaylistGeneratorsResponse.from_dict(playlist_generators_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


