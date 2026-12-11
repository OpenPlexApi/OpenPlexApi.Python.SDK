# TimelineBandwidths


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bandwidth** | [**List[Bandwidth]**](Bandwidth.md) |  | [optional] 

## Example

```python
from openplexapi.models.timeline_bandwidths import TimelineBandwidths

# TODO update the JSON string below
json = "{}"
# create an instance of TimelineBandwidths from a JSON string
timeline_bandwidths_instance = TimelineBandwidths.from_json(json)
# print the JSON string representation of the object
print(TimelineBandwidths.to_json())

# convert the object into a dict
timeline_bandwidths_dict = timeline_bandwidths_instance.to_dict()
# create an instance of TimelineBandwidths from a dict
timeline_bandwidths_from_dict = TimelineBandwidths.from_dict(timeline_bandwidths_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


