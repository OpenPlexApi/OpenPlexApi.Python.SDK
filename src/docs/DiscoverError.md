# DiscoverError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** |  | [optional] 
**message** | **str** |  | [optional] 
**status_code** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.discover_error import DiscoverError

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoverError from a JSON string
discover_error_instance = DiscoverError.from_json(json)
# print the JSON string representation of the object
print(DiscoverError.to_json())

# convert the object into a dict
discover_error_dict = discover_error_instance.to_dict()
# create an instance of DiscoverError from a dict
discover_error_from_dict = DiscoverError.from_dict(discover_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


