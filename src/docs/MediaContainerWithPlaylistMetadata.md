# MediaContainerWithPlaylistMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithPlaylistMetadataMediaContainer**](MediaContainerWithPlaylistMetadataMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_playlist_metadata import MediaContainerWithPlaylistMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithPlaylistMetadata from a JSON string
media_container_with_playlist_metadata_instance = MediaContainerWithPlaylistMetadata.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithPlaylistMetadata.to_json())

# convert the object into a dict
media_container_with_playlist_metadata_dict = media_container_with_playlist_metadata_instance.to_dict()
# create an instance of MediaContainerWithPlaylistMetadata from a dict
media_container_with_playlist_metadata_from_dict = MediaContainerWithPlaylistMetadata.from_dict(media_container_with_playlist_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


