# SectionLeavesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SectionLeavesResponseMediaContainer**](SectionLeavesResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.section_leaves_response import SectionLeavesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SectionLeavesResponse from a JSON string
section_leaves_response_instance = SectionLeavesResponse.from_json(json)
# print the JSON string representation of the object
print(SectionLeavesResponse.to_json())

# convert the object into a dict
section_leaves_response_dict = section_leaves_response_instance.to_dict()
# create an instance of SectionLeavesResponse from a dict
section_leaves_response_from_dict = SectionLeavesResponse.from_dict(section_leaves_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


