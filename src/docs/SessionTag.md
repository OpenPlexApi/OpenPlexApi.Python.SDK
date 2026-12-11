# SessionTag

Active-session credit tag with its session-specific identifier encoding.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**confidence** | **float** | Measure of the confidence of an automatic tag | [optional] 
**context** | **str** |  | [optional] 
**filter** | **str** | A filter parameter for querying other items with this tag. | [optional] 
**id** | [**SessionTagId**](SessionTagId.md) |  | [optional] 
**rating_key** | **str** | The rating key (Media ID) of this media item. Note: Although this is always an integer, it is represented as a string in the API. | [optional] 
**role** | **str** | The role this actor played | [optional] 
**tag** | **str** | The name of the tag. | 
**tag_key** | **str** | Plex identifier for this tag across servers and plex.tv. | [optional] 
**tag_type** | **int** |  | [optional] 
**thumb** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.session_tag import SessionTag

# TODO update the JSON string below
json = "{}"
# create an instance of SessionTag from a JSON string
session_tag_instance = SessionTag.from_json(json)
# print the JSON string representation of the object
print(SessionTag.to_json())

# convert the object into a dict
session_tag_dict = session_tag_instance.to_dict()
# create an instance of SessionTag from a dict
session_tag_from_dict = SessionTag.from_dict(session_tag_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


