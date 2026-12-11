# PlaylistGeneratorSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**advanced_subtitles** | [**GeneratorSettingAdvancedSubtitles**](GeneratorSettingAdvancedSubtitles.md) |  | [optional] 
**audio_boost** | **int** |  | [optional] 
**audio_channel_count** | **int** |  | [optional] 
**normalize_loudness** | **bool** | Whether the optimizer generator normalizes audio loudness. JSON boolean in MediaSettings, unlike the integer query option (PMS API 1.2.5). | [optional] 
**boost_dialog** | **bool** | Whether the optimizer generator boosts audio dialog. JSON boolean in MediaSettings, unlike the integer query option (PMS API 1.2.5). | [optional] 
**auto_adjust_quality** | **bool** |  | [optional] 
**auto_adjust_subtitle** | **bool** |  | [optional] 
**direct_play** | **bool** |  | [optional] 
**direct_stream** | **bool** |  | [optional] 
**direct_stream_audio** | **bool** |  | [optional] 
**disable_resolution_rotation** | **bool** |  | [optional] 
**max_video_bitrate** | **int** |  | [optional] 
**music_bitrate** | **int** |  | [optional] 
**peak_bitrate** | **int** |  | [optional] 
**photo_quality** | **int** |  | [optional] 
**photo_resolution** | **str** |  | [optional] 
**seconds_per_segment** | **int** |  | [optional] 
**subtitles** | [**GeneratorSettingSubtitlesEnabled**](GeneratorSettingSubtitlesEnabled.md) |  | [optional] 
**subtitle_size** | **int** |  | [optional] 
**video_bitrate** | **int** |  | [optional] 
**video_quality** | **int** |  | [optional] 
**video_resolution** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.playlist_generator_settings import PlaylistGeneratorSettings

# TODO update the JSON string below
json = "{}"
# create an instance of PlaylistGeneratorSettings from a JSON string
playlist_generator_settings_instance = PlaylistGeneratorSettings.from_json(json)
# print the JSON string representation of the object
print(PlaylistGeneratorSettings.to_json())

# convert the object into a dict
playlist_generator_settings_dict = playlist_generator_settings_instance.to_dict()
# create an instance of PlaylistGeneratorSettings from a dict
playlist_generator_settings_from_dict = PlaylistGeneratorSettings.from_dict(playlist_generator_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


