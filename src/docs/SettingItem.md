# SettingItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The setting&#39;s identifier. | [optional] 
**label** | **str** | User-friendly name in the language requested. | [optional] 
**summary** | **str** | Description in the language requested; absent where there is nothing to add to the label. | [optional] 
**value** | [**SettingItemValue**](SettingItemValue.md) |  | [optional] 
**default_value** | [**SettingDefaultValue**](SettingDefaultValue.md) |  | [optional] 

## Example

```python
from openplexapi.models.setting_item import SettingItem

# TODO update the JSON string below
json = "{}"
# create an instance of SettingItem from a JSON string
setting_item_instance = SettingItem.from_json(json)
# print the JSON string representation of the object
print(SettingItem.to_json())

# convert the object into a dict
setting_item_dict = setting_item_instance.to_dict()
# create an instance of SettingItem from a dict
setting_item_from_dict = SettingItem.from_dict(setting_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


