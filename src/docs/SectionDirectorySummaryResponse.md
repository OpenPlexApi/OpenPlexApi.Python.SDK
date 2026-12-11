# SectionDirectorySummaryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SectionDirectorySummaryResponseMediaContainer**](SectionDirectorySummaryResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.section_directory_summary_response import SectionDirectorySummaryResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SectionDirectorySummaryResponse from a JSON string
section_directory_summary_response_instance = SectionDirectorySummaryResponse.from_json(json)
# print the JSON string representation of the object
print(SectionDirectorySummaryResponse.to_json())

# convert the object into a dict
section_directory_summary_response_dict = section_directory_summary_response_instance.to_dict()
# create an instance of SectionDirectorySummaryResponse from a dict
section_directory_summary_response_from_dict = SectionDirectorySummaryResponse.from_dict(section_directory_summary_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


