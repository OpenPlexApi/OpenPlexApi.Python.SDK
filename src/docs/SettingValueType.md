# SettingValueType


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** | A value within the corresponding metadata enumeration. | [optional] 
**element_type** | [**List[SettingValue]**](SettingValue.md) |  | [optional] 
**range_element_type** | [**List[SettingValue]**](SettingValue.md) |  | [optional] 

## Example

```python
from openplexapi.models.setting_value_type import SettingValueType

# TODO update the JSON string below
json = "{}"
# create an instance of SettingValueType from a JSON string
setting_value_type_instance = SettingValueType.from_json(json)
# print the JSON string representation of the object
print(SettingValueType.to_json())

# convert the object into a dict
setting_value_type_dict = setting_value_type_instance.to_dict()
# create an instance of SettingValueType from a dict
setting_value_type_from_dict = SettingValueType.from_dict(setting_value_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


