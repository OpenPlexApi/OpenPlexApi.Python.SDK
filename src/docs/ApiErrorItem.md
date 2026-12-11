# ApiErrorItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | **int** |  | [optional] 
**message** | **str** |  | [optional] 
**status** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.api_error_item import ApiErrorItem

# TODO update the JSON string below
json = "{}"
# create an instance of ApiErrorItem from a JSON string
api_error_item_instance = ApiErrorItem.from_json(json)
# print the JSON string representation of the object
print(ApiErrorItem.to_json())

# convert the object into a dict
api_error_item_dict = api_error_item_instance.to_dict()
# create an instance of ApiErrorItem from a dict
api_error_item_from_dict = ApiErrorItem.from_dict(api_error_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


