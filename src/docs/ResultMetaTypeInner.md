# ResultMetaTypeInner

A type represented in this result.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**title** | **str** |  | [optional] 
**key** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.result_meta_type_inner import ResultMetaTypeInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResultMetaTypeInner from a JSON string
result_meta_type_inner_instance = ResultMetaTypeInner.from_json(json)
# print the JSON string representation of the object
print(ResultMetaTypeInner.to_json())

# convert the object into a dict
result_meta_type_inner_dict = result_meta_type_inner_instance.to_dict()
# create an instance of ResultMetaTypeInner from a dict
result_meta_type_inner_from_dict = ResultMetaTypeInner.from_dict(result_meta_type_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


