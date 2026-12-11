# GeneratorItemsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**GeneratorItemsResponseMediaContainer**](GeneratorItemsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.generator_items_response import GeneratorItemsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GeneratorItemsResponse from a JSON string
generator_items_response_instance = GeneratorItemsResponse.from_json(json)
# print the JSON string representation of the object
print(GeneratorItemsResponse.to_json())

# convert the object into a dict
generator_items_response_dict = generator_items_response_instance.to_dict()
# create an instance of GeneratorItemsResponse from a dict
generator_items_response_from_dict = GeneratorItemsResponse.from_dict(generator_items_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


