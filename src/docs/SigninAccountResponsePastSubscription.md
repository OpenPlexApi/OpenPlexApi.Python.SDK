# SigninAccountResponsePastSubscription


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**billing** | [**SigninAccountResponsePastSubscriptionBilling**](SigninAccountResponsePastSubscriptionBilling.md) |  | 
**canceled** | **bool** |  | [default to False]
**can_convert** | **bool** |  | [default to False]
**can_downgrade** | **bool** |  | [default to False]
**can_reactivate** | **bool** |  | [default to False]
**can_upgrade** | **bool** |  | [default to False]
**ends_at** | **int** | Subscription end time in Unix seconds, or null. | 
**grace_period** | **bool** |  | [default to False]
**id** | **str** |  | 
**mode** | **str** |  | 
**on_hold** | **bool** |  | [default to False]
**renews_at** | **int** | Subscription renewal time in Unix seconds, or null. | 
**state** | [**SigninAccountResponsePastSubscriptionState**](SigninAccountResponsePastSubscriptionState.md) |  | 
**transfer** | **str** |  | 

## Example

```python
from openplexapi.models.signin_account_response_past_subscription import SigninAccountResponsePastSubscription

# TODO update the JSON string below
json = "{}"
# create an instance of SigninAccountResponsePastSubscription from a JSON string
signin_account_response_past_subscription_instance = SigninAccountResponsePastSubscription.from_json(json)
# print the JSON string representation of the object
print(SigninAccountResponsePastSubscription.to_json())

# convert the object into a dict
signin_account_response_past_subscription_dict = signin_account_response_past_subscription_instance.to_dict()
# create an instance of SigninAccountResponsePastSubscription from a dict
signin_account_response_past_subscription_from_dict = SigninAccountResponsePastSubscription.from_dict(signin_account_response_past_subscription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


