# DecisionStream


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Optional title for the stream (e.g., language variant). | [optional] 
**format** | **str** | Format of the stream (e.g., srt). | [optional] 
**default** | **bool** | Indicates if this stream is default. | [optional] 
**album_gain** | [**StreamAlbumGain**](StreamAlbumGain.md) |  | [optional] 
**album_peak** | [**StreamAlbumPeak**](StreamAlbumPeak.md) |  | [optional] 
**album_range** | [**StreamAlbumRange**](StreamAlbumRange.md) |  | [optional] 
**audio_channel_layout** | **str** | Audio channel layout. | [optional] 
**bit_depth** | **int** | Bit depth of the video stream. | [optional] 
**bitrate** | **int** | Bitrate of the stream. | [optional] 
**bitrate_mode** | [**StreamBitrateMode**](StreamBitrateMode.md) |  | [optional] 
**can_auto_sync** | [**StreamCanAutoSync**](StreamCanAutoSync.md) |  | [optional] 
**channels** | **int** | Number of audio channels (for audio streams). | [optional] 
**chroma_location** | **str** | Chroma sample location. | [optional] 
**chroma_subsampling** | **str** | Chroma subsampling format. | [optional] 
**closed_captions** | **bool** |  | [optional] 
**codec** | **str** | Codec used by the stream. | [optional] 
**coded_height** | **int** | Coded video height. | [optional] 
**coded_width** | **int** | Coded video width. | [optional] 
**color_primaries** | **str** | Color primaries used. | [optional] 
**color_range** | **str** | Color range (e.g., tv). | [optional] 
**color_space** | **str** | Color space. | [optional] 
**color_trc** | **str** | Color transfer characteristics. | [optional] 
**display_title** | **str** | Display title for the stream. | [optional] 
**dovibl_compat_id** | **int** | Dolby Vision BL compatibility ID. | [optional] 
**dovibl_present** | **bool** | Indicates if Dolby Vision BL is present. | [optional] 
**doviel_present** | **bool** | Indicates if Dolby Vision EL is present. | [optional] 
**dovi_level** | **int** | Dolby Vision level. | [optional] 
**dovi_present** | **bool** | Indicates if Dolby Vision is present. | [optional] 
**dovi_profile** | **int** | Dolby Vision profile. | [optional] 
**dovirpu_present** | **bool** | Indicates if Dolby Vision RPU is present. | [optional] 
**dovi_version** | **str** | Dolby Vision version. | [optional] 
**dub** | **bool** | Indicates if the stream is a dub. | [optional] 
**embedded_in_video** | **str** |  | [optional] 
**end_ramp** | **str** | Loudness ramp end type. | [optional] 
**extended_display_title** | **str** | Extended display title for the stream. | [optional] 
**forced** | **bool** |  | [optional] 
**frame_rate** | **float** | Frame rate of the stream. | [optional] 
**gain** | [**StreamGain**](StreamGain.md) |  | [optional] 
**has_scaling_matrix** | **bool** |  | [optional] 
**header_compression** | **bool** | Indicates whether header compression is enabled. | [optional] 
**hearing_impaired** | **bool** | Indicates if the stream is for the hearing impaired. | [optional] 
**height** | **int** | Height of the video stream. | [optional] 
**index** | **int** | Index of the stream. | [optional] 
**language** | **str** | Language of the stream. | [optional] 
**language_code** | **str** | ISO language code. | [optional] 
**key** | **str** | Key to access this stream part. | [optional] 
**language_tag** | **str** | Language tag (e.g., en). | [optional] 
**level** | **int** | Video level. | [optional] 
**loudness** | [**StreamLoudness**](StreamLoudness.md) |  | [optional] 
**lra** | [**StreamLra**](StreamLra.md) |  | [optional] 
**min_lines** | [**StreamMinLines**](StreamMinLines.md) |  | [optional] 
**original** | **bool** | Indicates if this is the original stream. | [optional] 
**peak** | [**StreamPeak**](StreamPeak.md) |  | [optional] 
**perfect_match** | [**StreamPerfectMatch**](StreamPerfectMatch.md) |  | [optional] 
**profile** | **str** | Video profile. | [optional] 
**provider** | **str** | Lyric or subtitle provider name. | [optional] 
**provider_title** | **str** | Subtitle provider display name. | [optional] 
**ref_frames** | **int** | Number of reference frames. | [optional] 
**sampling_rate** | **int** | Sampling rate for the audio stream. | [optional] 
**scan_type** | **str** |  | [optional] 
**score** | [**StreamScore**](StreamScore.md) |  | [optional] 
**selected** | **bool** | Indicates if this stream is selected (applicable for audio streams). | [optional] 
**source_key** | **str** | Source identifier for the subtitle. | [optional] 
**start_ramp** | **str** | Loudness ramp start type. | [optional] 
**stream_identifier** | [**StreamStreamIdentifier**](StreamStreamIdentifier.md) |  | [optional] 
**stream_type** | **int** | Stream type:   - VIDEO &#x3D; 1 (Video stream)   - AUDIO &#x3D; 2 (Audio stream)   - SUBTITLE &#x3D; 3 (Subtitle stream)   - LYRICS &#x3D; 4 (Lyrics stream) | [optional] 
**timed** | [**StreamTimed**](StreamTimed.md) |  | [optional] 
**transient** | [**StreamTransient**](StreamTransient.md) |  | [optional] 
**user_id** | [**StreamUserID**](StreamUserID.md) |  | [optional] 
**visual_impaired** | **bool** | Whether this audio track is an audio description track. | [optional] 
**width** | **int** | Width of the video stream. | [optional] 
**id** | **int** | Unique stream identifier. | 
**can_normalize_loudness** | **bool** | For audio streams, true means PMS can attempt loudness normalization. Documented by the official PMS API 1.2.5 stream schema; presence is not guaranteed for every stream or projection. | [optional] 
**decision** | [**StreamDecision**](StreamDecision.md) |  | [optional] 
**location** | [**StreamLocation**](StreamLocation.md) |  | [optional] 

## Example

```python
from openplexapi.models.decision_stream import DecisionStream

# TODO update the JSON string below
json = "{}"
# create an instance of DecisionStream from a JSON string
decision_stream_instance = DecisionStream.from_json(json)
# print the JSON string representation of the object
print(DecisionStream.to_json())

# convert the object into a dict
decision_stream_dict = decision_stream_instance.to_dict()
# create an instance of DecisionStream from a dict
decision_stream_from_dict = DecisionStream.from_dict(decision_stream_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


