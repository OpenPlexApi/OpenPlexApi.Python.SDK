# SystemDevice

A client device recorded by PMS, distinct from a tuner or a Plex.tv resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Unique device ID. | [optional] 
**name** | **str** | Human-readable device name. | [optional] 
**platform** | **str** | Platform reported for the client device recorded by PMS. | [optional] 
**client_identifier** | **str** |  | [optional] 
**created_at** | **int** | Unix epoch datetime in seconds | [optional] 

## Example

```python
from openplexapi.models.system_device import SystemDevice

# TODO update the JSON string below
json = "{}"
# create an instance of SystemDevice from a JSON string
system_device_instance = SystemDevice.from_json(json)
# print the JSON string representation of the object
print(SystemDevice.to_json())

# convert the object into a dict
system_device_dict = system_device_instance.to_dict()
# create an instance of SystemDevice from a dict
system_device_from_dict = SystemDevice.from_dict(system_device_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


