# WebhookAccount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**id** | **int** |  | [optional] 
**thumb** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.webhook_account import WebhookAccount

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookAccount from a JSON string
webhook_account_instance = WebhookAccount.from_json(json)
# print the JSON string representation of the object
print(WebhookAccount.to_json())

# convert the object into a dict
webhook_account_dict = webhook_account_instance.to_dict()
# create an instance of WebhookAccount from a dict
webhook_account_from_dict = WebhookAccount.from_dict(webhook_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


