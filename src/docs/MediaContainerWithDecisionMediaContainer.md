# MediaContainerWithDecisionMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**direct_play_decision_code** | **int** |  | [optional] 
**direct_play_decision_text** | **str** |  | [optional] 
**general_decision_code** | **int** | Overall playback decision. The 1xxx range indicates playback can succeed; 2xxx indicates a general error, 3xxx a direct-play error, and 4xxx a transcode error. | [optional] 
**general_decision_text** | **str** | Text accompanying the overall playback decision. | [optional] 
**mde_decision_code** | **int** | The status of the playback evaluation when the client indicates &#x60;hasMDE&#x3D;1&#x60;. | [optional] 
**mde_decision_text** | **str** | Text accompanying the playback evaluation code. | [optional] 
**transcode_decision_code** | **int** |  | [optional] 
**transcode_decision_text** | **str** |  | [optional] 
**available_bandwidth** | **int** | The maximum available bitrate when the decision was rendered. | [optional] 
**metadata** | [**List[DecisionMetadata]**](DecisionMetadata.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_decision_media_container import MediaContainerWithDecisionMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithDecisionMediaContainer from a JSON string
media_container_with_decision_media_container_instance = MediaContainerWithDecisionMediaContainer.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithDecisionMediaContainer.to_json())

# convert the object into a dict
media_container_with_decision_media_container_dict = media_container_with_decision_media_container_instance.to_dict()
# create an instance of MediaContainerWithDecisionMediaContainer from a dict
media_container_with_decision_media_container_from_dict = MediaContainerWithDecisionMediaContainer.from_dict(media_container_with_decision_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


