# SectionDirectorySummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | [optional] 
**key** | **str** | The key for this navigation entry. | [optional] 
**title** | **str** | The display title of this navigation entry. | [optional] 

## Example

```python
from openplexapi.models.section_directory_summary import SectionDirectorySummary

# TODO update the JSON string below
json = "{}"
# create an instance of SectionDirectorySummary from a JSON string
section_directory_summary_instance = SectionDirectorySummary.from_json(json)
# print the JSON string representation of the object
print(SectionDirectorySummary.to_json())

# convert the object into a dict
section_directory_summary_dict = section_directory_summary_instance.to_dict()
# create an instance of SectionDirectorySummary from a dict
section_directory_summary_from_dict = SectionDirectorySummary.from_dict(section_directory_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


