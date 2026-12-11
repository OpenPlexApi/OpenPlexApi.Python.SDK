# ChannelResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**channel** | [**List[Channel]**](Channel.md) |  | [optional] 

## Example

```python
from openplexapi.models.channel_response_media_container import ChannelResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of ChannelResponseMediaContainer from a JSON string
channel_response_media_container_instance = ChannelResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(ChannelResponseMediaContainer.to_json())

# convert the object into a dict
channel_response_media_container_dict = channel_response_media_container_instance.to_dict()
# create an instance of ChannelResponseMediaContainer from a dict
channel_response_media_container_from_dict = ChannelResponseMediaContainer.from_dict(channel_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


