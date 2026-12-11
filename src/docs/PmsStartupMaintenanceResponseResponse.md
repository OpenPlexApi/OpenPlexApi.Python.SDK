# PmsStartupMaintenanceResponseResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **int** |  | 
**title** | **str** |  | 
**status** | **str** | Localized message for display, not a stable identifier. | 
**state** | **str** | Stable startup state, such as genericStartup or databaseMigration. | 
**phase** | **str** | Work phase when reported, such as migrating or optimizing. | [optional] 
**step** | **int** | Current step, counting from one, when reported. | [optional] 
**total_steps** | **int** |  | [optional] 
**progress** | **int** |  | [optional] 
**elapsed** | **int** | Seconds elapsed while the task is reporting progress. | [optional] 

## Example

```python
from openplexapi.models.pms_startup_maintenance_response_response import PmsStartupMaintenanceResponseResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PmsStartupMaintenanceResponseResponse from a JSON string
pms_startup_maintenance_response_response_instance = PmsStartupMaintenanceResponseResponse.from_json(json)
# print the JSON string representation of the object
print(PmsStartupMaintenanceResponseResponse.to_json())

# convert the object into a dict
pms_startup_maintenance_response_response_dict = pms_startup_maintenance_response_response_instance.to_dict()
# create an instance of PmsStartupMaintenanceResponseResponse from a dict
pms_startup_maintenance_response_response_from_dict = PmsStartupMaintenanceResponseResponse.from_dict(pms_startup_maintenance_response_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


