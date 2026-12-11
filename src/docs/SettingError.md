# SettingError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Setting named by the batch; absent for a batch-wide invalidBody error. | [optional] 
**reason** | [**SettingErrorReason**](SettingErrorReason.md) |  | 

## Example

```python
from openplexapi.models.setting_error import SettingError

# TODO update the JSON string below
json = "{}"
# create an instance of SettingError from a JSON string
setting_error_instance = SettingError.from_json(json)
# print the JSON string representation of the object
print(SettingError.to_json())

# convert the object into a dict
setting_error_dict = setting_error_instance.to_dict()
# create an instance of SettingError from a dict
setting_error_from_dict = SettingError.from_dict(setting_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


