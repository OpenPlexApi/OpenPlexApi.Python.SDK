# LibrarySection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Display title of the library section. | [optional] 
**type** | [**MediaTypeString**](MediaTypeString.md) |  | 
**agent** | **str** |  | [optional] 
**allow_sync** | [**AllowSync**](AllowSync.md) |  | [optional] 
**art** | **str** |  | [optional] 
**composite** | **str** |  | [optional] 
**content** | **bool** |  | [optional] 
**content_changed_at** | **int** | Unix epoch datetime in seconds | [optional] 
**created_at** | **int** | Unix epoch datetime in seconds | [optional] 
**directory** | **bool** |  | [optional] 
**filters** | **bool** |  | [optional] 
**hidden** | [**BoolIntOrString**](BoolIntOrString.md) |  | [optional] 
**key** | **str** |  | [optional] 
**language** | **str** |  | 
**location** | [**List[SectionLocation]**](SectionLocation.md) |  | [optional] 
**refreshing** | **bool** | Indicates whether this section is currently scanning | [optional] 
**scanned_at** | **int** | Unix epoch datetime in seconds | [optional] 
**scanner** | **str** |  | [optional] 
**thumb** | **str** |  | [optional] 
**updated_at** | **int** | Unix epoch datetime in seconds | [optional] 
**uuid** | **str** | UUID identifying the library section. | 
**metadata_agent_provider_group_id** | **int** | Unique numeric identifier for a metadata provider group. | [optional] 

## Example

```python
from openplexapi.models.library_section import LibrarySection

# TODO update the JSON string below
json = "{}"
# create an instance of LibrarySection from a JSON string
library_section_instance = LibrarySection.from_json(json)
# print the JSON string representation of the object
print(LibrarySection.to_json())

# convert the object into a dict
library_section_dict = library_section_instance.to_dict()
# create an instance of LibrarySection from a dict
library_section_from_dict = LibrarySection.from_dict(library_section_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


