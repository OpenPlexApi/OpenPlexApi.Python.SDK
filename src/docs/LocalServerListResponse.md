# LocalServerListResponse

PMS local server discovery response, as decoded by the pinned Patina servers() consumer.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LocalServerListResponseMediaContainer**](LocalServerListResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.local_server_list_response import LocalServerListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LocalServerListResponse from a JSON string
local_server_list_response_instance = LocalServerListResponse.from_json(json)
# print the JSON string representation of the object
print(LocalServerListResponse.to_json())

# convert the object into a dict
local_server_list_response_dict = local_server_list_response_instance.to_dict()
# create an instance of LocalServerListResponse from a dict
local_server_list_response_from_dict = LocalServerListResponse.from_dict(local_server_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


