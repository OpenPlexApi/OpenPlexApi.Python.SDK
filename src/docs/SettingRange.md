# SettingRange

Range value; endpoints are preserved as supplied and may be in either order.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start** | **float** | Where the range starts. | 
**end** | **float** | Where the range ends. | 

## Example

```python
from openplexapi.models.setting_range import SettingRange

# TODO update the JSON string below
json = "{}"
# create an instance of SettingRange from a JSON string
setting_range_instance = SettingRange.from_json(json)
# print the JSON string representation of the object
print(SettingRange.to_json())

# convert the object into a dict
setting_range_dict = setting_range_instance.to_dict()
# create an instance of SettingRange from a dict
setting_range_from_dict = SettingRange.from_dict(setting_range_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


