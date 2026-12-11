# MediaContainerWithDecision

Playback evaluation for the requested item. Result codes are container attributes; part and stream decisions are attached to the corresponding media part and stream.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithDecisionMediaContainer**](MediaContainerWithDecisionMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_decision import MediaContainerWithDecision

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithDecision from a JSON string
media_container_with_decision_instance = MediaContainerWithDecision.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithDecision.to_json())

# convert the object into a dict
media_container_with_decision_dict = media_container_with_decision_instance.to_dict()
# create an instance of MediaContainerWithDecision from a dict
media_container_with_decision_from_dict = MediaContainerWithDecision.from_dict(media_container_with_decision_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


