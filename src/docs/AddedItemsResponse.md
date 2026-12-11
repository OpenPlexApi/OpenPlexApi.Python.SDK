# AddedItemsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**AddedItemsResponseMediaContainer**](AddedItemsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.added_items_response import AddedItemsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AddedItemsResponse from a JSON string
added_items_response_instance = AddedItemsResponse.from_json(json)
# print the JSON string representation of the object
print(AddedItemsResponse.to_json())

# convert the object into a dict
added_items_response_dict = added_items_response_instance.to_dict()
# create an instance of AddedItemsResponse from a dict
added_items_response_from_dict = AddedItemsResponse.from_dict(added_items_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


