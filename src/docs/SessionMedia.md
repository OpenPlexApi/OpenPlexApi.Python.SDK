# SessionMedia


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**aspect_ratio** | **float** |  | [optional] 
**audio_channels** | **int** |  | [optional] 
**audio_codec** | **str** |  | [optional] 
**audio_profile** | **str** |  | [optional] 
**bitrate** | **int** |  | [optional] 
**container** | **str** |  | [optional] 
**duration** | **int** |  | [optional] 
**has64bit_offsets** | **bool** |  | [optional] 
**has_voice_activity** | [**MediaHasVoiceActivity**](MediaHasVoiceActivity.md) |  | [optional] 
**height** | **int** |  | [optional] 
**optimized_for_streaming** | [**MediaOptimizedForStreaming**](MediaOptimizedForStreaming.md) |  | [optional] 
**selected** | **bool** | Whether this media version is selected for playback. | [optional] 
**uuid** | **str** | Unique identifier for this media instance. | [optional] 
**video_codec** | **str** |  | [optional] 
**video_frame_rate** | **str** |  | [optional] 
**video_profile** | **str** |  | [optional] 
**video_resolution** | **str** |  | [optional] 
**width** | **int** |  | [optional] 
**id** | [**SessionMediaId**](SessionMediaId.md) |  | 
**part** | [**List[SessionPart]**](SessionPart.md) |  | [optional] 

## Example

```python
from openplexapi.models.session_media import SessionMedia

# TODO update the JSON string below
json = "{}"
# create an instance of SessionMedia from a JSON string
session_media_instance = SessionMedia.from_json(json)
# print the JSON string representation of the object
print(SessionMedia.to_json())

# convert the object into a dict
session_media_dict = session_media_instance.to_dict()
# create an instance of SessionMedia from a dict
session_media_from_dict = SessionMedia.from_dict(session_media_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


