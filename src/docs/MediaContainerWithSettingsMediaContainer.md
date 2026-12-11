# MediaContainerWithSettingsMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**setting** | [**List[Setting]**](Setting.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_settings_media_container import MediaContainerWithSettingsMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithSettingsMediaContainer from a JSON string
media_container_with_settings_media_container_instance = MediaContainerWithSettingsMediaContainer.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithSettingsMediaContainer.to_json())

# convert the object into a dict
media_container_with_settings_media_container_dict = media_container_with_settings_media_container_instance.to_dict()
# create an instance of MediaContainerWithSettingsMediaContainer from a dict
media_container_with_settings_media_container_from_dict = MediaContainerWithSettingsMediaContainer.from_dict(media_container_with_settings_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


