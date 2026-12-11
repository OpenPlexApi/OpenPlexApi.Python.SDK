# LegacyLibrarySectionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LegacyLibrarySectionResponseMediaContainer**](LegacyLibrarySectionResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.legacy_library_section_response import LegacyLibrarySectionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyLibrarySectionResponse from a JSON string
legacy_library_section_response_instance = LegacyLibrarySectionResponse.from_json(json)
# print the JSON string representation of the object
print(LegacyLibrarySectionResponse.to_json())

# convert the object into a dict
legacy_library_section_response_dict = legacy_library_section_response_instance.to_dict()
# create an instance of LegacyLibrarySectionResponse from a dict
legacy_library_section_response_from_dict = LegacyLibrarySectionResponse.from_dict(legacy_library_section_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


