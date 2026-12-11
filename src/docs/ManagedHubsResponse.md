# ManagedHubsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ManagedHubsResponseMediaContainer**](ManagedHubsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.managed_hubs_response import ManagedHubsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ManagedHubsResponse from a JSON string
managed_hubs_response_instance = ManagedHubsResponse.from_json(json)
# print the JSON string representation of the object
print(ManagedHubsResponse.to_json())

# convert the object into a dict
managed_hubs_response_dict = managed_hubs_response_instance.to_dict()
# create an instance of ManagedHubsResponse from a dict
managed_hubs_response_from_dict = ManagedHubsResponse.from_dict(managed_hubs_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


