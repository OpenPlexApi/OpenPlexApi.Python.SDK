# Media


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
**id** | **int** |  | [optional] 
**part** | [**List[Part]**](Part.md) |  | [optional] 

## Example

```python
from openplexapi.models.media import Media

# TODO update the JSON string below
json = "{}"
# create an instance of Media from a JSON string
media_instance = Media.from_json(json)
# print the JSON string representation of the object
print(Media.to_json())

# convert the object into a dict
media_dict = media_instance.to_dict()
# create an instance of Media from a dict
media_from_dict = Media.from_dict(media_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


