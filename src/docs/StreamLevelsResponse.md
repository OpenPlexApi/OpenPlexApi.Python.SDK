# StreamLevelsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**StreamLevelsResponseMediaContainer**](StreamLevelsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.stream_levels_response import StreamLevelsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of StreamLevelsResponse from a JSON string
stream_levels_response_instance = StreamLevelsResponse.from_json(json)
# print the JSON string representation of the object
print(StreamLevelsResponse.to_json())

# convert the object into a dict
stream_levels_response_dict = stream_levels_response_instance.to_dict()
# create an instance of StreamLevelsResponse from a dict
stream_levels_response_from_dict = StreamLevelsResponse.from_dict(stream_levels_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


