# SectionDirectorySummaryResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**allow_camera_upload** | **bool** |  | [optional] 
**allow_channel_access** | **bool** |  | [optional] 
**allow_media_deletion** | **bool** |  | [optional] 
**allow_sharing** | **bool** |  | [optional] 
**allow_sync** | **bool** |  | [optional] 
**allow_tuners** | **bool** |  | [optional] 
**background_processing** | **bool** |  | [optional] 
**certificate** | **bool** |  | [optional] 
**companion_proxy** | **bool** |  | [optional] 
**country_code** | **str** |  | [optional] 
**diagnostics** | **List[str]** | Comma-separated list of enabled diagnostics modules. | [optional] 
**event_stream** | **bool** |  | [optional] 
**friendly_name** | **str** |  | [optional] 
**hub_search** | **bool** |  | [optional] 
**item_clusters** | **bool** |  | [optional] 
**livetv** | **int** |  | [optional] 
**machine_identifier** | **object** |  | [optional] 
**media_providers** | **bool** |  | [optional] 
**multiuser** | **bool** |  | [optional] 
**music_analysis** | **int** |  | [optional] 
**my_plex** | **bool** |  | [optional] 
**my_plex_mapping_state** | **object** |  | [optional] 
**my_plex_signin_state** | **object** |  | [optional] 
**my_plex_subscription** | **bool** |  | [optional] 
**my_plex_username** | **str** |  | [optional] 
**offline_transcode** | **int** | Whether offline transcoding is enabled. | [optional] 
**owner_features** | **List[str]** | List of enabled owner features. | [optional] 
**platform** | **str** |  | [optional] 
**platform_version** | **str** |  | [optional] 
**plugin_host** | **bool** |  | [optional] 
**push_notifications** | **bool** |  | [optional] 
**read_only_libraries** | **bool** |  | [optional] 
**streaming_brain_abr_version** | **int** |  | [optional] 
**streaming_brain_version** | **int** |  | [optional] 
**sync** | **bool** |  | [optional] 
**transcoder_active_video_sessions** | **int** |  | [optional] 
**transcoder_audio** | **bool** |  | [optional] 
**transcoder_lyrics** | **bool** |  | [optional] 
**transcoder_photo** | **bool** |  | [optional] 
**transcoder_subtitles** | **bool** |  | [optional] 
**transcoder_video** | **bool** |  | [optional] 
**transcoder_video_bitrates** | **List[str]** | List of supported transcoder video bitrates. | [optional] 
**transcoder_video_qualities** | **List[str]** | List of supported transcoder video qualities. | [optional] 
**transcoder_video_resolutions** | **List[str]** | List of supported transcoder video resolutions. | [optional] 
**updated_at** | **int** |  | [optional] 
**updater** | **bool** |  | [optional] 
**version** | **str** |  | [optional] 
**voice_search** | **bool** |  | [optional] 
**directory** | [**List[SectionDirectorySummary]**](SectionDirectorySummary.md) |  | [optional] 

## Example

```python
from openplexapi.models.section_directory_summary_response_media_container import SectionDirectorySummaryResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of SectionDirectorySummaryResponseMediaContainer from a JSON string
section_directory_summary_response_media_container_instance = SectionDirectorySummaryResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(SectionDirectorySummaryResponseMediaContainer.to_json())

# convert the object into a dict
section_directory_summary_response_media_container_dict = section_directory_summary_response_media_container_instance.to_dict()
# create an instance of SectionDirectorySummaryResponseMediaContainer from a dict
section_directory_summary_response_media_container_from_dict = SectionDirectorySummaryResponseMediaContainer.from_dict(section_directory_summary_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


