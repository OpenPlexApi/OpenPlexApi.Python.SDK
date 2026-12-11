# MetadataPart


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
**id** | **int** |  | [optional] 
**stream** | [**List[MetadataStream]**](MetadataStream.md) |  | [optional] 

## Example

```python
from openplexapi.models.metadata_part import MetadataPart

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataPart from a JSON string
metadata_part_instance = MetadataPart.from_json(json)
# print the JSON string representation of the object
print(MetadataPart.to_json())

# convert the object into a dict
metadata_part_dict = metadata_part_instance.to_dict()
# create an instance of MetadataPart from a dict
metadata_part_from_dict = MetadataPart.from_dict(metadata_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


