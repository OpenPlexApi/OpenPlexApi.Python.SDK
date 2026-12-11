# MediaContainerWithNestedMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithNestedMetadataMediaContainer**](MediaContainerWithNestedMetadataMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_nested_metadata import MediaContainerWithNestedMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithNestedMetadata from a JSON string
media_container_with_nested_metadata_instance = MediaContainerWithNestedMetadata.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithNestedMetadata.to_json())

# convert the object into a dict
media_container_with_nested_metadata_dict = media_container_with_nested_metadata_instance.to_dict()
# create an instance of MediaContainerWithNestedMetadata from a dict
media_container_with_nested_metadata_from_dict = MediaContainerWithNestedMetadata.from_dict(media_container_with_nested_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


