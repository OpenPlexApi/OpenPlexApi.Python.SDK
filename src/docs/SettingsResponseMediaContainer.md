# SettingsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**setting** | [**List[ServerSetting]**](ServerSetting.md) |  | [optional] 
**meta** | [**SettingsMeta**](SettingsMeta.md) |  | [optional] 

## Example

```python
from openplexapi.models.settings_response_media_container import SettingsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of SettingsResponseMediaContainer from a JSON string
settings_response_media_container_instance = SettingsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(SettingsResponseMediaContainer.to_json())

# convert the object into a dict
settings_response_media_container_dict = settings_response_media_container_instance.to_dict()
# create an instance of SettingsResponseMediaContainer from a dict
settings_response_media_container_from_dict = SettingsResponseMediaContainer.from_dict(settings_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


