# LibrarySectionDetailResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibrarySectionDetailResponseMediaContainer**](LibrarySectionDetailResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_section_detail_response import LibrarySectionDetailResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySectionDetailResponse from a JSON string
library_section_detail_response_instance = LibrarySectionDetailResponse.from_json(json)
# print the JSON string representation of the object
print(LibrarySectionDetailResponse.to_json())

# convert the object into a dict
library_section_detail_response_dict = library_section_detail_response_instance.to_dict()
# create an instance of LibrarySectionDetailResponse from a dict
library_section_detail_response_from_dict = LibrarySectionDetailResponse.from_dict(library_section_detail_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


