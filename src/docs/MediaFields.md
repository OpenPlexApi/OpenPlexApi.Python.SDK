# MediaFields

Media attributes shared by library and active-session representations, excluding identifiers and parts.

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

## Example

```python
from openplexapi.models.media_fields import MediaFields

# TODO update the JSON string below
json = "{}"
# create an instance of MediaFields from a JSON string
media_fields_instance = MediaFields.from_json(json)
# print the JSON string representation of the object
print(MediaFields.to_json())

# convert the object into a dict
media_fields_dict = media_fields_instance.to_dict()
# create an instance of MediaFields from a dict
media_fields_from_dict = MediaFields.from_dict(media_fields_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


