# TimelineReportResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**TimelineReportResponseMediaContainer**](TimelineReportResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.timeline_report_response import TimelineReportResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TimelineReportResponse from a JSON string
timeline_report_response_instance = TimelineReportResponse.from_json(json)
# print the JSON string representation of the object
print(TimelineReportResponse.to_json())

# convert the object into a dict
timeline_report_response_dict = timeline_report_response_instance.to_dict()
# create an instance of TimelineReportResponse from a dict
timeline_report_response_from_dict = TimelineReportResponse.from_dict(timeline_report_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


