# BackgroundTasksResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**transcode_job** | [**List[TranscodeJob]**](TranscodeJob.md) |  | [optional] 

## Example

```python
from openplexapi.models.background_tasks_response_media_container import BackgroundTasksResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of BackgroundTasksResponseMediaContainer from a JSON string
background_tasks_response_media_container_instance = BackgroundTasksResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(BackgroundTasksResponseMediaContainer.to_json())

# convert the object into a dict
background_tasks_response_media_container_dict = background_tasks_response_media_container_instance.to_dict()
# create an instance of BackgroundTasksResponseMediaContainer from a dict
background_tasks_response_media_container_from_dict = BackgroundTasksResponseMediaContainer.from_dict(background_tasks_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


