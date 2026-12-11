# DiscoverErrorResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | [**DiscoverError**](DiscoverError.md) |  | [optional] 

## Example

```python
from openplexapi.models.discover_error_response import DiscoverErrorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverErrorResponse from a JSON string
discover_error_response_instance = DiscoverErrorResponse.from_json(json)
# print the JSON string representation of the object
print(DiscoverErrorResponse.to_json())

# convert the object into a dict
discover_error_response_dict = discover_error_response_instance.to_dict()
# create an instance of DiscoverErrorResponse from a dict
discover_error_response_from_dict = DiscoverErrorResponse.from_dict(discover_error_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


