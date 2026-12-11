# SectionMediaFacet

A value and display label for a media facet in a library section.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | The key for this navigation entry. | [optional] 
**title** | **str** | The display title of this navigation entry. | [optional] 

## Example

```python
from openplexapi.models.section_media_facet import SectionMediaFacet

# TODO update the JSON string below
json = "{}"
# create an instance of SectionMediaFacet from a JSON string
section_media_facet_instance = SectionMediaFacet.from_json(json)
# print the JSON string representation of the object
print(SectionMediaFacet.to_json())

# convert the object into a dict
section_media_facet_dict = section_media_facet_instance.to_dict()
# create an instance of SectionMediaFacet from a dict
section_media_facet_from_dict = SectionMediaFacet.from_dict(section_media_facet_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


