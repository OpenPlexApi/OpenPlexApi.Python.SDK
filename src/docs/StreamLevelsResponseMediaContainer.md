# StreamLevelsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**level** | [**List[Level]**](Level.md) |  | [optional] 
**total_samples** | **str** | The total number of samples (as a string) | [optional] 

## Example

```python
from openplexapi.models.stream_levels_response_media_container import StreamLevelsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of StreamLevelsResponseMediaContainer from a JSON string
stream_levels_response_media_container_instance = StreamLevelsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(StreamLevelsResponseMediaContainer.to_json())

# convert the object into a dict
stream_levels_response_media_container_dict = stream_levels_response_media_container_instance.to_dict()
# create an instance of StreamLevelsResponseMediaContainer from a dict
stream_levels_response_media_container_from_dict = StreamLevelsResponseMediaContainer.from_dict(stream_levels_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


