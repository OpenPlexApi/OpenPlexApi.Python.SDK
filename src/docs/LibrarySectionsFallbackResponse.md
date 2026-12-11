# LibrarySectionsFallbackResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibrarySectionsFallbackResponseMediaContainer**](LibrarySectionsFallbackResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_sections_fallback_response import LibrarySectionsFallbackResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionsFallbackResponse from a JSON string
library_sections_fallback_response_instance = LibrarySectionsFallbackResponse.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionsFallbackResponse.to_json())

# convert the object into a dict
library_sections_fallback_response_dict = library_sections_fallback_response_instance.to_dict()
# create an instance of LibrarySectionsFallbackResponse from a dict
library_sections_fallback_response_from_dict = LibrarySectionsFallbackResponse.from_dict(library_sections_fallback_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


