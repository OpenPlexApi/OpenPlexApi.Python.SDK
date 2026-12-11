# UpdatedPlayQueueResponse

Updated queue and its current item window, as documented in the [Plex PMS reference](https://developer.plex.tv/pms/).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**UpdatedPlayQueueResponseMediaContainer**](UpdatedPlayQueueResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse

# TODO update the JSON string below
json = "{}"
# create an instance of UpdatedPlayQueueResponse from a JSON string
updated_play_queue_response_instance = UpdatedPlayQueueResponse.from_json(json)
# print the JSON string representation of the object
print(UpdatedPlayQueueResponse.to_json())

# convert the object into a dict
updated_play_queue_response_dict = updated_play_queue_response_instance.to_dict()
# create an instance of UpdatedPlayQueueResponse from a dict
updated_play_queue_response_from_dict = UpdatedPlayQueueResponse.from_dict(updated_play_queue_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


