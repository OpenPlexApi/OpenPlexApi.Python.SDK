# WebhookServer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**uuid** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.webhook_server import WebhookServer

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookServer from a JSON string
webhook_server_instance = WebhookServer.from_json(json)
# print the JSON string representation of the object
print(WebhookServer.to_json())

# convert the object into a dict
webhook_server_dict = webhook_server_instance.to_dict()
# create an instance of WebhookServer from a dict
webhook_server_from_dict = WebhookServer.from_dict(webhook_server_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


