# PmsStartupMaintenanceResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**response** | [**PmsStartupMaintenanceResponseResponse**](PmsStartupMaintenanceResponseResponse.md) |  | 

## Example

```python
from openplexapi.models.pms_startup_maintenance_response import PmsStartupMaintenanceResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PmsStartupMaintenanceResponse from a JSON string
pms_startup_maintenance_response_instance = PmsStartupMaintenanceResponse.from_json(json)
# print the JSON string representation of the object
print(PmsStartupMaintenanceResponse.to_json())

# convert the object into a dict
pms_startup_maintenance_response_dict = pms_startup_maintenance_response_instance.to_dict()
# create an instance of PmsStartupMaintenanceResponse from a dict
pms_startup_maintenance_response_from_dict = PmsStartupMaintenanceResponse.from_dict(pms_startup_maintenance_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


