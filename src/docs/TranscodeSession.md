# TranscodeSession

The transcode session if item is currently being transcoded

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**complete** | **bool** |  | [optional] 
**context** | **str** |  | [optional] 
**duration** | **int** |  | [optional] 
**error** | **bool** |  | [optional] 
**key** | **str** |  | [optional] 
**progress** | **float** |  | [optional] 
**protocol** | **str** |  | [optional] 
**size** | **int** |  | [optional] 
**source_audio_codec** | **str** |  | [optional] 
**source_video_codec** | **str** |  | [optional] 
**speed** | **float** |  | [optional] 
**throttled** | **bool** |  | [optional] 
**transcode_hw_full_pipeline** | **bool** |  | [optional] 
**transcode_hw_requested** | **bool** |  | [optional] 
**video_decision** | **str** | Video processing decision reported by the transcode session. | [optional] 
**audio_decision** | **str** | Audio processing decision reported by the transcode session. | [optional] 
**subtitle_decision** | **str** | Subtitle processing decision reported by the transcode session. | [optional] 
**video_codec** | **str** |  | [optional] 
**audio_codec** | **str** |  | [optional] 
**transcode_hw_decoding** | **str** | Hardware API reported for video decoding, when present. | [optional] 
**transcode_hw_encoding** | **str** | Hardware API reported for video encoding, when present. | [optional] 
**container** | **str** |  | [optional] 
**audio_channels** | **int** |  | [optional] 
**width** | **int** |  | [optional] 
**height** | **int** |  | [optional] 
**transcode_hw_decoding_title** | **str** | Display name of the hardware decoding backend reported by the session. | [optional] 
**transcode_hw_encoding_title** | **str** | Display name of the hardware encoding backend reported by the session. | [optional] 

## Example

```python
from openplexapi.models.transcode_session import TranscodeSession

# TODO update the JSON string below
json = "{}"
# create an instance of TranscodeSession from a JSON string
transcode_session_instance = TranscodeSession.from_json(json)
# print the JSON string representation of the object
print(TranscodeSession.to_json())

# convert the object into a dict
transcode_session_dict = transcode_session_instance.to_dict()
# create an instance of TranscodeSession from a dict
transcode_session_from_dict = TranscodeSession.from_dict(transcode_session_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


