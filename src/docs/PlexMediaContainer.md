# PlexMediaContainer

`MediaContainer` is the root element of most Plex API responses. It serves as a generic container for various types of content (Metadata, Hubs, Directories, etc.) and includes pagination information (offset, size, totalSize) when applicable. Common attributes: - identifier: Unique identifier for this container - size: Number of items in this response page - totalSize: Total number of items available (for pagination) - offset: Starting index of this page (for pagination) The container often \"hoists\" common attributes from its children. For example, if all tracks in a container share the same album title, the `parentTitle` attribute may appear on the MediaContainer rather than being repeated on each track.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 

## Example

```python
from openplexapi.models.plex_media_container import PlexMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of PlexMediaContainer from a JSON string
plex_media_container_instance = PlexMediaContainer.from_json(json)
# print the JSON string representation of the object
print(PlexMediaContainer.to_json())

# convert the object into a dict
plex_media_container_dict = plex_media_container_instance.to_dict()
# create an instance of PlexMediaContainer from a dict
plex_media_container_from_dict = PlexMediaContainer.from_dict(plex_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


