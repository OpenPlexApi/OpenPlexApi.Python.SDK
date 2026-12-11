# UpdaterStatus

Status of the PMS updater.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**checked_at** | **int** | Timestamp of the last update check. | [optional] 
**download_url** | **str** | The URL where the update is available. | [optional] 
**release** | [**List[Release]**](Release.md) |  | [optional] 
**status** | **int** | The current error code (0 means no error). | [optional] 

## Example

```python
from openplexapi.models.updater_status import UpdaterStatus

# TODO update the JSON string below
json = "{}"
# create an instance of UpdaterStatus from a JSON string
updater_status_instance = UpdaterStatus.from_json(json)
# print the JSON string representation of the object
print(UpdaterStatus.to_json())

# convert the object into a dict
updater_status_dict = updater_status_instance.to_dict()
# create an instance of UpdaterStatus from a dict
updater_status_from_dict = UpdaterStatus.from_dict(updater_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


