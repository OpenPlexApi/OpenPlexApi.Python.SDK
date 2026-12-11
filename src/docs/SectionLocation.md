# SectionLocation

Represents a top-level location on disk where media in this library section is stored.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**path** | **str** | The path of where this directory exists on disk | [optional] 

## Example

```python
from openplexapi.models.section_location import SectionLocation

# TODO update the JSON string below
json = "{}"
# create an instance of SectionLocation from a JSON string
section_location_instance = SectionLocation.from_json(json)
# print the JSON string representation of the object
print(SectionLocation.to_json())

# convert the object into a dict
section_location_dict = section_location_instance.to_dict()
# create an instance of SectionLocation from a dict
section_location_from_dict = SectionLocation.from_dict(section_location_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


