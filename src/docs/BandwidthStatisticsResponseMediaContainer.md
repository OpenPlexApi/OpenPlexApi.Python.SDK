# BandwidthStatisticsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**statistics_bandwidth** | [**List[BandwidthSample]**](BandwidthSample.md) |  | [optional] 

## Example

```python
from openplexapi.models.bandwidth_statistics_response_media_container import BandwidthStatisticsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of BandwidthStatisticsResponseMediaContainer from a JSON string
bandwidth_statistics_response_media_container_instance = BandwidthStatisticsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(BandwidthStatisticsResponseMediaContainer.to_json())

# convert the object into a dict
bandwidth_statistics_response_media_container_dict = bandwidth_statistics_response_media_container_instance.to_dict()
# create an instance of BandwidthStatisticsResponseMediaContainer from a dict
bandwidth_statistics_response_media_container_from_dict = BandwidthStatisticsResponseMediaContainer.from_dict(bandwidth_statistics_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


