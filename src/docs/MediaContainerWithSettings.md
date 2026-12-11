# MediaContainerWithSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithSettingsMediaContainer**](MediaContainerWithSettingsMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_settings import MediaContainerWithSettings

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithSettings from a JSON string
media_container_with_settings_instance = MediaContainerWithSettings.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithSettings.to_json())

# convert the object into a dict
media_container_with_settings_dict = media_container_with_settings_instance.to_dict()
# create an instance of MediaContainerWithSettings from a dict
media_container_with_settings_from_dict = MediaContainerWithSettings.from_dict(media_container_with_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


