# SettingLabelValue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** | A value within the corresponding metadata enumeration. | [optional] 
**label** | **str** | User-friendly name for the value in the requested language. | [optional] 

## Example

```python
from openplexapi.models.setting_label_value import SettingLabelValue

# TODO update the JSON string below
json = "{}"
# create an instance of SettingLabelValue from a JSON string
setting_label_value_instance = SettingLabelValue.from_json(json)
# print the JSON string representation of the object
print(SettingLabelValue.to_json())

# convert the object into a dict
setting_label_value_dict = setting_label_value_instance.to_dict()
# create an instance of SettingLabelValue from a dict
setting_label_value_from_dict = SettingLabelValue.from_dict(setting_label_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


