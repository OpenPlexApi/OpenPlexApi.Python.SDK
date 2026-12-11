# TimelineReportResponseMediaContainer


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
**diagnostics** | **str** | Comma-separated diagnostic modules, as documented by PMS API 1.2.5. | [optional] 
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
**owner_features** | **str** | Comma-separated features enabled for the server owner, as documented by PMS API 1.2.5. | [optional] 
**platform** | **str** |  | [optional] 
**platform_version** | **str** |  | [optional] 
**plugin_host** | **bool** |  | [optional] 
**push_notifications** | **bool** |  | [optional] 
**read_only_libraries** | **bool** |  | [optional] 
**stream_display_title_includes_format** | **bool** | Whether stream displayTitle includes its format. Varies with X-Plex-Product and is omitted rather than false when inapplicable (PMS API 1.2.4, PM-5906). | [optional] 
**streaming_brain_abr_version** | **int** |  | [optional] 
**streaming_brain_version** | **int** |  | [optional] 
**sync** | **bool** |  | [optional] 
**transcoder_active_video_sessions** | **int** |  | [optional] 
**transcoder_audio** | **bool** |  | [optional] 
**transcoder_lyrics** | **bool** |  | [optional] 
**transcoder_photo** | **bool** |  | [optional] 
**transcoder_subtitles** | **bool** |  | [optional] 
**transcoder_video** | **bool** |  | [optional] 
**transcoder_video_bitrates** | **str** | Comma-separated suggested transcoder bitrates in the official PMS API 1.2.5 JSON example. | [optional] 
**transcoder_video_qualities** | **str** | Comma-separated transcoder video quality choices, as documented by PMS API 1.2.5. | [optional] 
**transcoder_video_resolutions** | **str** | Comma-separated suggested resolutions corresponding to bitrate choices in the official PMS API 1.2.5 JSON example. | [optional] 
**updated_at** | **int** |  | [optional] 
**updater** | **bool** |  | [optional] 
**version** | **str** |  | [optional] 
**voice_search** | **bool** |  | [optional] 
**bandwidths** | [**TimelineBandwidths**](TimelineBandwidths.md) | A list of media times and bandwidths when trascoding is using with auto adjustment of bandwidth | [optional] 
**play_queue_id** | **int** | The play queue ID when playback originates from a queue. | [optional] 
**termination_code** | **int** | A code describing why the session was terminated by the server. | [optional] 
**termination_text** | **str** | A user friendly and localized text describing why the session was terminated by the server. | [optional] 

## Example

```python
from openplexapi.models.timeline_report_response_media_container import TimelineReportResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of TimelineReportResponseMediaContainer from a JSON string
timeline_report_response_media_container_instance = TimelineReportResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(TimelineReportResponseMediaContainer.to_json())

# convert the object into a dict
timeline_report_response_media_container_dict = timeline_report_response_media_container_instance.to_dict()
# create an instance of TimelineReportResponseMediaContainer from a dict
timeline_report_response_media_container_from_dict = TimelineReportResponseMediaContainer.from_dict(timeline_report_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


