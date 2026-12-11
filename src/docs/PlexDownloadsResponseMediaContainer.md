# PlexDownloadsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**directory** | [**List[Directory]**](Directory.md) |  | [optional] 
**size** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.plex_downloads_response_media_container import PlexDownloadsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of PlexDownloadsResponseMediaContainer from a JSON string
plex_downloads_response_media_container_instance = PlexDownloadsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(PlexDownloadsResponseMediaContainer.to_json())

# convert the object into a dict
plex_downloads_response_media_container_dict = plex_downloads_response_media_container_instance.to_dict()
# create an instance of PlexDownloadsResponseMediaContainer from a dict
plex_downloads_response_media_container_from_dict = PlexDownloadsResponseMediaContainer.from_dict(plex_downloads_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


