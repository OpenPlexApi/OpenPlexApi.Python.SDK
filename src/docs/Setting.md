# Setting

A configuration setting or preference

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**SettingType**](SettingType.md) |  | [optional] 
**default** | [**SettingDefault**](SettingDefault.md) |  | [optional] 
**advanced** | **bool** | Whether the setting is considered advanced and normally hidden from the user | [optional] 
**enum_values** | **str** | The possible values for this setting if restricted. The list is &#x60;|&#x60; separated with &#x60;value:name&#x60; entries. | [optional] 
**group** | **str** | The group name of this setting to aid in display of a hierarchy | [optional] 
**hidden** | **bool** | Whether the setting is hidden or not | [optional] 
**id** | **str** | The query parameter name for this setting | [optional] 
**label** | **str** | A user-friendly name for the setting | [optional] 
**summary** | **str** | A description of the setting | [optional] 
**value** | [**SettingValue**](SettingValue.md) |  | [optional] 

## Example

```python
from openplexapi.models.setting import Setting

# TODO update the JSON string below
json = "{}"
# create an instance of Setting from a JSON string
setting_instance = Setting.from_json(json)
# print the JSON string representation of the object
print(Setting.to_json())

# convert the object into a dict
setting_dict = setting_instance.to_dict()
# create an instance of Setting from a dict
setting_from_dict = Setting.from_dict(setting_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


