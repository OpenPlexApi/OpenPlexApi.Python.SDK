# DVR


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device** | [**List[Device]**](Device.md) |  | [optional] 
**key** | **str** |  | [optional] 
**language** | **str** |  | [optional] 
**lineup** | **str** |  | [optional] 
**uuid** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.dvr import DVR

# TODO update the JSON string below
json = "{}"
# create an instance of DVR from a JSON string
dvr_instance = DVR.from_json(json)
# print the JSON string representation of the object
print(DVR.to_json())

# convert the object into a dict
dvr_dict = dvr_instance.to_dict()
# create an instance of DVR from a dict
dvr_from_dict = DVR.from_dict(dvr_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


