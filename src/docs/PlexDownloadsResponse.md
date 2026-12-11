# PlexDownloadsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**PlexDownloadsResponseMediaContainer**](PlexDownloadsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.plex_downloads_response import PlexDownloadsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlexDownloadsResponse from a JSON string
plex_downloads_response_instance = PlexDownloadsResponse.from_json(json)
# print the JSON string representation of the object
print(PlexDownloadsResponse.to_json())

# convert the object into a dict
plex_downloads_response_dict = plex_downloads_response_instance.to_dict()
# create an instance of PlexDownloadsResponse from a dict
plex_downloads_response_from_dict = PlexDownloadsResponse.from_dict(plex_downloads_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


