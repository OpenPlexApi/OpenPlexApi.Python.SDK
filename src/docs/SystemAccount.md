# SystemAccount

Server-local system account, distinct from a Plex.tv account profile.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** | Name of the server-local system account. | [optional] 
**key** | **str** |  | [optional] 
**default_audio_language** | **str** | Preferred audio language of the server-local account. | [optional] 
**auto_select_audio** | **bool** | Whether automatic audio selection is enabled for the server-local account. | [optional] 
**default_subtitle_language** | **str** | Preferred subtitle language of the server-local account. | [optional] 
**subtitle_mode** | **int** | Subtitle selection mode of the server-local account. No exhaustive mode set is established by the pinned fixture. | [optional] 
**thumb** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.system_account import SystemAccount

# TODO update the JSON string below
json = "{}"
# create an instance of SystemAccount from a JSON string
system_account_instance = SystemAccount.from_json(json)
# print the JSON string representation of the object
print(SystemAccount.to_json())

# convert the object into a dict
system_account_dict = system_account_instance.to_dict()
# create an instance of SystemAccount from a dict
system_account_from_dict = SystemAccount.from_dict(system_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


