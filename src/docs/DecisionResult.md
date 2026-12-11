# DecisionResult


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
**available_bandwidth** | **int** | The maximum bitrate set when the item was added to the queue. | [optional] 

## Example

```python
from openplexapi.models.decision_result import DecisionResult

# TODO update the JSON string below
json = "{}"
# create an instance of DecisionResult from a JSON string
decision_result_instance = DecisionResult.from_json(json)
# print the JSON string representation of the object
print(DecisionResult.to_json())

# convert the object into a dict
decision_result_dict = decision_result_instance.to_dict()
# create an instance of DecisionResult from a dict
decision_result_from_dict = DecisionResult.from_dict(decision_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


