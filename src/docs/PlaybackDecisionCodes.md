# PlaybackDecisionCodes


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**direct_play_decision_code** | **int** |  | [optional] 
**direct_play_decision_text** | **str** |  | [optional] 
**general_decision_code** | **int** | Overall playback decision. The 1xxx range indicates playback can succeed; 2xxx indicates a general error, 3xxx a direct-play error, and 4xxx a transcode error. | [optional] 
**general_decision_text** | **str** | Text accompanying the overall playback decision. | [optional] 
**mde_decision_code** | **int** | The status of the playback evaluation when the client indicates &#x60;hasMDE&#x3D;1&#x60;. | [optional] 
**mde_decision_text** | **str** | Text accompanying the playback evaluation code. | [optional] 
**transcode_decision_code** | **int** |  | [optional] 
**transcode_decision_text** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.playback_decision_codes import PlaybackDecisionCodes

# TODO update the JSON string below
json = "{}"
# create an instance of PlaybackDecisionCodes from a JSON string
playback_decision_codes_instance = PlaybackDecisionCodes.from_json(json)
# print the JSON string representation of the object
print(PlaybackDecisionCodes.to_json())

# convert the object into a dict
playback_decision_codes_dict = playback_decision_codes_instance.to_dict()
# create an instance of PlaybackDecisionCodes from a dict
playback_decision_codes_from_dict = PlaybackDecisionCodes.from_dict(playback_decision_codes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


