# ResultMeta

Additional information describing the result, when supplied by the provider. Distinct from the Metadata array of library items.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**List[ResultMetaTypeInner]**](ResultMetaTypeInner.md) |  | [optional] 

## Example

```python
from openplexapi.models.result_meta import ResultMeta

# TODO update the JSON string below
json = "{}"
# create an instance of ResultMeta from a JSON string
result_meta_instance = ResultMeta.from_json(json)
# print the JSON string representation of the object
print(ResultMeta.to_json())

# convert the object into a dict
result_meta_dict = result_meta_instance.to_dict()
# create an instance of ResultMeta from a dict
result_meta_from_dict = ResultMeta.from_dict(result_meta_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


