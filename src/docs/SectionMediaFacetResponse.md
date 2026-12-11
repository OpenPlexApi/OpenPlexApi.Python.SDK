# SectionMediaFacetResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SectionMediaFacetResponseMediaContainer**](SectionMediaFacetResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.section_media_facet_response import SectionMediaFacetResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SectionMediaFacetResponse from a JSON string
section_media_facet_response_instance = SectionMediaFacetResponse.from_json(json)
# print the JSON string representation of the object
print(SectionMediaFacetResponse.to_json())

# convert the object into a dict
section_media_facet_response_dict = section_media_facet_response_instance.to_dict()
# create an instance of SectionMediaFacetResponse from a dict
section_media_facet_response_from_dict = SectionMediaFacetResponse.from_dict(section_media_facet_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


