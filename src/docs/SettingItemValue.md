# SettingItemValue

Value held by this list entry, of the enclosing list's elementType. This is an entry value, not the top-level value of a list setting (PMS API 1.2.5).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **float** | Where the range starts. | 
**end** | **float** | Where the range ends. | 

## Example

```python
from openplexapi.models.setting_item_value import SettingItemValue

# TODO update the JSON string below
json = "{}"
# create an instance of SettingItemValue from a JSON string
setting_item_value_instance = SettingItemValue.from_json(json)
# print the JSON string representation of the object
print(SettingItemValue.to_json())

# convert the object into a dict
setting_item_value_dict = setting_item_value_instance.to_dict()
# create an instance of SettingItemValue from a dict
setting_item_value_from_dict = SettingItemValue.from_dict(setting_item_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


