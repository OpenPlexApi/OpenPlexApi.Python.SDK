# HubItemsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**HubItemsResponseMediaContainer**](HubItemsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.hub_items_response import HubItemsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of HubItemsResponse from a JSON string
hub_items_response_instance = HubItemsResponse.from_json(json)
# print the JSON string representation of the object
print(HubItemsResponse.to_json())

# convert the object into a dict
hub_items_response_dict = hub_items_response_instance.to_dict()
# create an instance of HubItemsResponse from a dict
hub_items_response_from_dict = HubItemsResponse.from_dict(hub_items_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


