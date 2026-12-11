# LibrarySectionsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibrarySectionsResponseMediaContainer**](LibrarySectionsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_sections_response import LibrarySectionsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionsResponse from a JSON string
library_sections_response_instance = LibrarySectionsResponse.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionsResponse.to_json())

# convert the object into a dict
library_sections_response_dict = library_sections_response_instance.to_dict()
# create an instance of LibrarySectionsResponse from a dict
library_sections_response_from_dict = LibrarySectionsResponse.from_dict(library_sections_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


