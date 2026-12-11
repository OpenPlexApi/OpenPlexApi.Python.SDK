# MediaContainerWithTags


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithTagsMediaContainer**](MediaContainerWithTagsMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_tags import MediaContainerWithTags

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithTags from a JSON string
media_container_with_tags_instance = MediaContainerWithTags.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithTags.to_json())

# convert the object into a dict
media_container_with_tags_dict = media_container_with_tags_instance.to_dict()
# create an instance of MediaContainerWithTags from a dict
media_container_with_tags_from_dict = MediaContainerWithTags.from_dict(media_container_with_tags_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


