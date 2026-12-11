# MetadataTag

A variety of extra information about a metadata item is included as tags. These tags use their own element names such as `Genre`, `Writer`, `Directory`, and `Role`. Individual tag types may introduce their own extra attributes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confidence** | **float** | Measure of the confidence of an automatic tag | [optional] 
**context** | **str** |  | [optional] 
**filter** | **str** | A filter parameter for querying other items with this tag. | [optional] 
**id** | **int** |  | [optional] 
**rating_key** | **str** | The rating key (Media ID) of this media item. Note: Although this is always an integer, it is represented as a string in the API. | [optional] 
**role** | **str** | The role this actor played | [optional] 
**tag** | **str** | The name of the tag. | [optional] 
**tag_key** | **str** | Plex identifier for this tag across servers and plex.tv. | [optional] 
**tag_type** | **int** |  | [optional] 
**thumb** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.metadata_tag import MetadataTag

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataTag from a JSON string
metadata_tag_instance = MetadataTag.from_json(json)
# print the JSON string representation of the object
print(MetadataTag.to_json())

# convert the object into a dict
metadata_tag_dict = metadata_tag_instance.to_dict()
# create an instance of MetadataTag from a dict
metadata_tag_from_dict = MetadataTag.from_dict(metadata_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


