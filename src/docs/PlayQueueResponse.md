# PlayQueueResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**PlayQueueResponseMediaContainer**](PlayQueueResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.play_queue_response import PlayQueueResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlayQueueResponse from a JSON string
play_queue_response_instance = PlayQueueResponse.from_json(json)
# print the JSON string representation of the object
print(PlayQueueResponse.to_json())

# convert the object into a dict
play_queue_response_dict = play_queue_response_instance.to_dict()
# create an instance of PlayQueueResponse from a dict
play_queue_response_from_dict = PlayQueueResponse.from_dict(play_queue_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


