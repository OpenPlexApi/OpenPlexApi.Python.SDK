# DeviceStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**DeviceStatusResponseMediaContainer**](DeviceStatusResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.device_status_response import DeviceStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceStatusResponse from a JSON string
device_status_response_instance = DeviceStatusResponse.from_json(json)
# print the JSON string representation of the object
print(DeviceStatusResponse.to_json())

# convert the object into a dict
device_status_response_dict = device_status_response_instance.to_dict()
# create an instance of DeviceStatusResponse from a dict
device_status_response_from_dict = DeviceStatusResponse.from_dict(device_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


