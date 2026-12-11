# WebhookPlayer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**local** | **bool** |  | [optional] 
**public_address** | **str** |  | [optional] 
**uuid** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.webhook_player import WebhookPlayer

# TODO update the JSON string below
json = "{}"
# create an instance of WebhookPlayer from a JSON string
webhook_player_instance = WebhookPlayer.from_json(json)
# print the JSON string representation of the object
print(WebhookPlayer.to_json())

# convert the object into a dict
webhook_player_dict = webhook_player_instance.to_dict()
# create an instance of WebhookPlayer from a dict
webhook_player_from_dict = WebhookPlayer.from_dict(webhook_player_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


