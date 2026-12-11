# BandwidthStatisticsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**BandwidthStatisticsResponseMediaContainer**](BandwidthStatisticsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.bandwidth_statistics_response import BandwidthStatisticsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of BandwidthStatisticsResponse from a JSON string
bandwidth_statistics_response_instance = BandwidthStatisticsResponse.from_json(json)
# print the JSON string representation of the object
print(BandwidthStatisticsResponse.to_json())

# convert the object into a dict
bandwidth_statistics_response_dict = bandwidth_statistics_response_instance.to_dict()
# create an instance of BandwidthStatisticsResponse from a dict
bandwidth_statistics_response_from_dict = BandwidthStatisticsResponse.from_dict(bandwidth_statistics_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


