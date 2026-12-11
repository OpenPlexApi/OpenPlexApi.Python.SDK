# EPGLanguagesResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**language** | [**List[EPGLanguage]**](EPGLanguage.md) |  | [optional] 

## Example

```python
from openplexapi.models.epg_languages_response_media_container import EPGLanguagesResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of EPGLanguagesResponseMediaContainer from a JSON string
epg_languages_response_media_container_instance = EPGLanguagesResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(EPGLanguagesResponseMediaContainer.to_json())

# convert the object into a dict
epg_languages_response_media_container_dict = epg_languages_response_media_container_instance.to_dict()
# create an instance of EPGLanguagesResponseMediaContainer from a dict
epg_languages_response_media_container_from_dict = EPGLanguagesResponseMediaContainer.from_dict(epg_languages_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


