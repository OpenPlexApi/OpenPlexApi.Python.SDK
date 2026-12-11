# Marker


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | [**MarkerType**](MarkerType.md) |  | [optional] 
**color** | **str** |  | [optional] 
**end_time_offset** | **int** |  | [optional] 
**id** | **int** |  | [optional] 
**start_time_offset** | **int** |  | [optional] 
**final** | **bool** | Whether the credits marker runs to the end of the item, when reported. | [optional] 

## Example

```python
from openplexapi.models.marker import Marker

# TODO update the JSON string below
json = "{}"
# create an instance of Marker from a JSON string
marker_instance = Marker.from_json(json)
# print the JSON string representation of the object
print(Marker.to_json())

# convert the object into a dict
marker_dict = marker_instance.to_dict()
# create an instance of Marker from a dict
marker_from_dict = Marker.from_dict(marker_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


