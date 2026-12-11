# LegacySharingSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allow_sync** | **str** | Sharing permission encoded as the strings &#39;0&#39; (disabled) or &#39;1&#39; (enabled) by the legacy sharing client. | [optional] 
**allow_camera_upload** | **str** | Sharing permission encoded as the strings &#39;0&#39; (disabled) or &#39;1&#39; (enabled) by the legacy sharing client. | [optional] 
**allow_channels** | **str** | Sharing permission encoded as the strings &#39;0&#39; (disabled) or &#39;1&#39; (enabled) by the legacy sharing client. | [optional] 
**filter_movies** | **str** | Serialized sharing filter produced by the Plex account client. An empty string clears the filter; this is not a JSON object. | [optional] 
**filter_television** | **str** | Serialized sharing filter produced by the Plex account client. An empty string clears the filter; this is not a JSON object. | [optional] 
**filter_music** | **str** | Serialized sharing filter produced by the Plex account client. An empty string clears the filter; this is not a JSON object. | [optional] 

## Example

```python
from openplexapi.models.legacy_sharing_settings import LegacySharingSettings

# TODO update the JSON string below
json = "{}"
# create an instance of LegacySharingSettings from a JSON string
legacy_sharing_settings_instance = LegacySharingSettings.from_json(json)
# print the JSON string representation of the object
print(LegacySharingSettings.to_json())

# convert the object into a dict
legacy_sharing_settings_dict = legacy_sharing_settings_instance.to_dict()
# create an instance of LegacySharingSettings from a dict
legacy_sharing_settings_from_dict = LegacySharingSettings.from_dict(legacy_sharing_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


