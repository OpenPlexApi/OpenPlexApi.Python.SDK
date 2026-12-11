# LibrarySectionListingResponse

A page of library items with section and list-view information.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibrarySectionListingResponseMediaContainer**](LibrarySectionListingResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_section_listing_response import LibrarySectionListingResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionListingResponse from a JSON string
library_section_listing_response_instance = LibrarySectionListingResponse.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionListingResponse.to_json())

# convert the object into a dict
library_section_listing_response_dict = library_section_listing_response_instance.to_dict()
# create an instance of LibrarySectionListingResponse from a dict
library_section_listing_response_from_dict = LibrarySectionListingResponse.from_dict(library_section_listing_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


