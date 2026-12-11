# SubscriptionTemplateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SubscriptionTemplateResponseMediaContainer**](SubscriptionTemplateResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.subscription_template_response import SubscriptionTemplateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SubscriptionTemplateResponse from a JSON string
subscription_template_response_instance = SubscriptionTemplateResponse.from_json(json)
# print the JSON string representation of the object
print(SubscriptionTemplateResponse.to_json())

# convert the object into a dict
subscription_template_response_dict = subscription_template_response_instance.to_dict()
# create an instance of SubscriptionTemplateResponse from a dict
subscription_template_response_from_dict = SubscriptionTemplateResponse.from_dict(subscription_template_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


