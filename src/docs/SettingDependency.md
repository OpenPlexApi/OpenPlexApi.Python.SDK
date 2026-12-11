# SettingDependency


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Identifier of the setting named by this rule. The referenced setting is never a list or range (PMS API 1.2.5). | 
**value** | [**SettingDependencyValue**](SettingDependencyValue.md) |  | 
**condition** | [**SettingDependencyCondition**](SettingDependencyCondition.md) |  | [optional] 

## Example

```python
from openplexapi.models.setting_dependency import SettingDependency

# TODO update the JSON string below
json = "{}"
# create an instance of SettingDependency from a JSON string
setting_dependency_instance = SettingDependency.from_json(json)
# print the JSON string representation of the object
print(SettingDependency.to_json())

# convert the object into a dict
setting_dependency_dict = setting_dependency_instance.to_dict()
# create an instance of SettingDependency from a dict
setting_dependency_from_dict = SettingDependency.from_dict(setting_dependency_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


