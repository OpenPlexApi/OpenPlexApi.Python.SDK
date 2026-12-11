# MediaContainerWithMetadata

Library results can carry metadata items under different element names. Photo library results can include Directory, Photo, or Video as well as Metadata. Each array uses the same item fields; its absence does not imply an empty library or a different item type.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MetadataPage**](MetadataPage.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_metadata import MediaContainerWithMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithMetadata from a JSON string
media_container_with_metadata_instance = MediaContainerWithMetadata.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithMetadata.to_json())

# convert the object into a dict
media_container_with_metadata_dict = media_container_with_metadata_instance.to_dict()
# create an instance of MediaContainerWithMetadata from a dict
media_container_with_metadata_from_dict = MediaContainerWithMetadata.from_dict(media_container_with_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


