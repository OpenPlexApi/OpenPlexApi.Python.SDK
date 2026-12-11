# Bandwidth


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bandwidth** | **int** | The bandwidth at this time in kbps | [optional] 
**resolution** | **str** | The user-friendly resolution at this time | [optional] 
**time** | **int** | Media playback time where this bandwidth started | [optional] 

## Example

```python
from openplexapi.models.bandwidth import Bandwidth

# TODO update the JSON string below
json = "{}"
# create an instance of Bandwidth from a JSON string
bandwidth_instance = Bandwidth.from_json(json)
# print the JSON string representation of the object
print(Bandwidth.to_json())

# convert the object into a dict
bandwidth_dict = bandwidth_instance.to_dict()
# create an instance of Bandwidth from a dict
bandwidth_from_dict = Bandwidth.from_dict(bandwidth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


