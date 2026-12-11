# MediaContainerWithArtwork


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithArtworkMediaContainer**](MediaContainerWithArtworkMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_artwork import MediaContainerWithArtwork

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithArtwork from a JSON string
media_container_with_artwork_instance = MediaContainerWithArtwork.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithArtwork.to_json())

# convert the object into a dict
media_container_with_artwork_dict = media_container_with_artwork_instance.to_dict()
# create an instance of MediaContainerWithArtwork from a dict
media_container_with_artwork_from_dict = MediaContainerWithArtwork.from_dict(media_container_with_artwork_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


