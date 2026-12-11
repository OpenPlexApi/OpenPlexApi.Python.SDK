# SettingListUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The setting&#39;s identifier. | 
**value** | [**SettingUpdateValue**](SettingUpdateValue.md) |  | [optional] 

## Example

```python
from openplexapi.models.setting_list_update import SettingListUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of SettingListUpdate from a JSON string
setting_list_update_instance = SettingListUpdate.from_json(json)
# print the JSON string representation of the object
print(SettingListUpdate.to_json())

# convert the object into a dict
setting_list_update_dict = setting_list_update_instance.to_dict()
# create an instance of SettingListUpdate from a dict
setting_list_update_from_dict = SettingListUpdate.from_dict(setting_list_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


