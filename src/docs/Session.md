# Session

Information about the playback session

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Title of the media being played. | [optional] 
**bandwidth** | **int** | The bandwidth used by this client&#39;s playback in kbps | [optional] 
**id** | **str** | The id of the playback session | [optional] 
**location** | [**PlaybackSessionLocation**](PlaybackSessionLocation.md) |  | [optional] 
**session_key** | **str** | Unique session key for this playback session. | [optional] 
**user_id** | **int** | ID of the user owning this session. | [optional] 
**uuid** | **str** | UUID of the playback session. | [optional] 

## Example

```python
from openplexapi.models.session import Session

# TODO update the JSON string below
json = "{}"
# create an instance of Session from a JSON string
session_instance = Session.from_json(json)
# print the JSON string representation of the object
print(Session.to_json())

# convert the object into a dict
session_dict = session_instance.to_dict()
# create an instance of Session from a dict
session_from_dict = Session.from_dict(session_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


