# BandwidthSample


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_id** | **int** | Server-local account identifier associated with the traffic. | [optional] 
**device_id** | **int** | Device identifier associated with the traffic. | [optional] 
**at** | **int** | Time bin timestamp in Unix seconds. | [optional] 
**bytes** | **int** | Bytes transferred in this statistics record. | [optional] 
**lan** | **bool** | Whether traffic was local. JSON response encoding is boolean, distinct from the integer query filter. | [optional] 
**timespan** | **int** | Statistics bin-size selector associated with the sample. | [optional] 

## Example

```python
from openplexapi.models.bandwidth_sample import BandwidthSample

# TODO update the JSON string below
json = "{}"
# create an instance of BandwidthSample from a JSON string
bandwidth_sample_instance = BandwidthSample.from_json(json)
# print the JSON string representation of the object
print(BandwidthSample.to_json())

# convert the object into a dict
bandwidth_sample_dict = bandwidth_sample_instance.to_dict()
# create an instance of BandwidthSample from a dict
bandwidth_sample_from_dict = BandwidthSample.from_dict(bandwidth_sample_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


