# LibraryTagsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibraryTagsResponseMediaContainer**](LibraryTagsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_tags_response import LibraryTagsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryTagsResponse from a JSON string
library_tags_response_instance = LibraryTagsResponse.from_json(json)
# print the JSON string representation of the object
print(LibraryTagsResponse.to_json())

# convert the object into a dict
library_tags_response_dict = library_tags_response_instance.to_dict()
# create an instance of LibraryTagsResponse from a dict
library_tags_response_from_dict = LibraryTagsResponse.from_dict(library_tags_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


