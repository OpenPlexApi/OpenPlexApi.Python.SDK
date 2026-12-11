# LibraryBrowseResponse

Library items from a browse operation that accepts includeMeta.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibraryBrowseResponseMediaContainer**](LibraryBrowseResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_browse_response import LibraryBrowseResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryBrowseResponse from a JSON string
library_browse_response_instance = LibraryBrowseResponse.from_json(json)
# print the JSON string representation of the object
print(LibraryBrowseResponse.to_json())

# convert the object into a dict
library_browse_response_dict = library_browse_response_instance.to_dict()
# create an instance of LibraryBrowseResponse from a dict
library_browse_response_from_dict = LibraryBrowseResponse.from_dict(library_browse_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


