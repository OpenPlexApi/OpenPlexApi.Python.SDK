# SystemDevicesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SystemDevicesResponseMediaContainer**](SystemDevicesResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.system_devices_response import SystemDevicesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SystemDevicesResponse from a JSON string
system_devices_response_instance = SystemDevicesResponse.from_json(json)
# print the JSON string representation of the object
print(SystemDevicesResponse.to_json())

# convert the object into a dict
system_devices_response_dict = system_devices_response_instance.to_dict()
# create an instance of SystemDevicesResponse from a dict
system_devices_response_from_dict = SystemDevicesResponse.from_dict(system_devices_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


