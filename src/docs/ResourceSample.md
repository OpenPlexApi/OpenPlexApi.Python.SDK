# ResourceSample


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**at** | **int** | Time bin timestamp in Unix seconds. | [optional] 
**timespan** | **int** | Statistics bin-size selector associated with the sample. | [optional] 
**host_cpu_utilization** | **float** | Host CPU utilization reported by PMS; no bound is inferred from sample values. | [optional] 
**host_memory_utilization** | **float** | Host memory utilization reported by PMS. | [optional] 
**process_cpu_utilization** | **float** | PMS process CPU utilization; no bound is inferred from sample values. | [optional] 
**process_memory_utilization** | **float** | PMS process memory utilization reported by PMS. | [optional] 

## Example

```python
from openplexapi.models.resource_sample import ResourceSample

# TODO update the JSON string below
json = "{}"
# create an instance of ResourceSample from a JSON string
resource_sample_instance = ResourceSample.from_json(json)
# print the JSON string representation of the object
print(ResourceSample.to_json())

# convert the object into a dict
resource_sample_dict = resource_sample_instance.to_dict()
# create an instance of ResourceSample from a dict
resource_sample_from_dict = ResourceSample.from_dict(resource_sample_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


