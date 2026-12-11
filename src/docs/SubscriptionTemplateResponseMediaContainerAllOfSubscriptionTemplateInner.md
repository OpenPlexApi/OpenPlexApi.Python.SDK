# SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_subscription** | [**List[SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner]**](SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner.md) |  | [optional] 

## Example

```python
from openplexapi.models.subscription_template_response_media_container_all_of_subscription_template_inner import SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInner

# TODO update the JSON string below
json = "{}"
# create an instance of SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInner from a JSON string
subscription_template_response_media_container_all_of_subscription_template_inner_instance = SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInner.from_json(json)
# print the JSON string representation of the object
print(SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInner.to_json())

# convert the object into a dict
subscription_template_response_media_container_all_of_subscription_template_inner_dict = subscription_template_response_media_container_all_of_subscription_template_inner_instance.to_dict()
# create an instance of SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInner from a dict
subscription_template_response_media_container_all_of_subscription_template_inner_from_dict = SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInner.from_dict(subscription_template_response_media_container_all_of_subscription_template_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


