# SessionPart

Active-session part; a transcoded part can omit key.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accessible** | **bool** | Indicates if the part is accessible. | [optional] 
**audio_profile** | **str** |  | [optional] 
**container** | **str** | The container of the media file, such as &#x60;mp4&#x60; or &#x60;mkv&#x60; | [optional] 
**deep_analysis_version** | **int** | Deep analysis version for this part. | [optional] 
**duration** | **int** | The duration of the media item, in milliseconds | [optional] 
**exists** | **bool** | Indicates if the part exists. | [optional] 
**file** | **str** | The local file path at which the part is stored on the server | [optional] 
**has64bit_offsets** | **bool** |  | [optional] 
**indexes** | **str** |  | [optional] 
**key** | **str** | The key from which the media can be streamed | [optional] 
**optimized_for_streaming** | **bool** |  | [optional] 
**packet_length** | **int** | RTP packet length for streaming. | [optional] 
**protocol** | **str** | Streaming protocol (e.g. dash, hls, direct). | [optional] 
**required_bandwidths** | **str** | Comma-separated list of bandwidth requirements. | [optional] 
**size** | **int** | The size of the media, in bytes | [optional] 
**sync_item_id** | **int** | Mobile sync item association ID. | [optional] 
**sync_state** | **str** | Sync state (e.g. pending, downloaded, processing). | [optional] 
**video_profile** | **str** |  | [optional] 
**id** | [**SessionPartId**](SessionPartId.md) |  | 
**stream** | [**List[SessionStream]**](SessionStream.md) |  | [optional] 
**decision** | [**PartDecision**](PartDecision.md) |  | [optional] 
**selected** | **bool** | Whether this part was selected. | [optional] 
**bitrate** | **int** |  | [optional] 
**height** | **int** |  | [optional] 
**width** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.session_part import SessionPart

# TODO update the JSON string below
json = "{}"
# create an instance of SessionPart from a JSON string
session_part_instance = SessionPart.from_json(json)
# print the JSON string representation of the object
print(SessionPart.to_json())

# convert the object into a dict
session_part_dict = session_part_instance.to_dict()
# create an instance of SessionPart from a dict
session_part_from_dict = SessionPart.from_dict(session_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


