# SettingFlags


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**advanced** | **bool** | Setting is normally shown only when advanced preferences are requested. | [optional] 
**hidden** | **bool** | Setting is not meant to appear in a settings UI. | [optional] 
**plex_pass** | **bool** | Setting is part of Plex Pass. | [optional] 

## Example

```python
from openplexapi.models.setting_flags import SettingFlags

# TODO update the JSON string below
json = "{}"
# create an instance of SettingFlags from a JSON string
setting_flags_instance = SettingFlags.from_json(json)
# print the JSON string representation of the object
print(SettingFlags.to_json())

# convert the object into a dict
setting_flags_dict = setting_flags_instance.to_dict()
# create an instance of SettingFlags from a dict
setting_flags_from_dict = SettingFlags.from_dict(setting_flags_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


