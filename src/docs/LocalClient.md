# LocalClient

Local discovery record used by PMS /clients and /servers consumers, distinct from a Plex.tv resource with account access tokens and connection arrays.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**host** | **str** |  | [optional] 
**address** | **str** |  | [optional] 
**port** | **int** |  | [optional] 
**machine_identifier** | **str** |  | [optional] 
**version** | **str** |  | [optional] 
**protocol** | **str** |  | [optional] 
**product** | **str** |  | [optional] 
**device_class** | **str** |  | [optional] 
**protocol_version** | **str** |  | [optional] 
**protocol_capabilities** | **str** | Comma-separated capabilities reported by the discovered player. | [optional] 

## Example

```python
from openplexapi.models.local_client import LocalClient

# TODO update the JSON string below
json = "{}"
# create an instance of LocalClient from a JSON string
local_client_instance = LocalClient.from_json(json)
# print the JSON string representation of the object
print(LocalClient.to_json())

# convert the object into a dict
local_client_dict = local_client_instance.to_dict()
# create an instance of LocalClient from a dict
local_client_from_dict = LocalClient.from_dict(local_client_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


