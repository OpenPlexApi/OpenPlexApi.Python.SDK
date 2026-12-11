# BoolIntOrString

A boolean encoded as 0 or 1, either as a JSON integer or as its string equivalent. Zero means false; one means true.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.bool_int_or_string import BoolIntOrString

# TODO update the JSON string below
json = "{}"
# create an instance of BoolIntOrString from a JSON string
bool_int_or_string_instance = BoolIntOrString.from_json(json)
# print the JSON string representation of the object
print(BoolIntOrString.to_json())

# convert the object into a dict
bool_int_or_string_dict = bool_int_or_string_instance.to_dict()
# create an instance of BoolIntOrString from a dict
bool_int_or_string_from_dict = BoolIntOrString.from_dict(bool_int_or_string_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


