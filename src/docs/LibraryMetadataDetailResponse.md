# LibraryMetadataDetailResponse

Metadata detail within its library section. The item may include external IDs without a query expansion.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibraryMetadataDetailResponseMediaContainer**](LibraryMetadataDetailResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_metadata_detail_response import LibraryMetadataDetailResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryMetadataDetailResponse from a JSON string
library_metadata_detail_response_instance = LibraryMetadataDetailResponse.from_json(json)
# print the JSON string representation of the object
print(LibraryMetadataDetailResponse.to_json())

# convert the object into a dict
library_metadata_detail_response_dict = library_metadata_detail_response_instance.to_dict()
# create an instance of LibraryMetadataDetailResponse from a dict
library_metadata_detail_response_from_dict = LibraryMetadataDetailResponse.from_dict(library_metadata_detail_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


