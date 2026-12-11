# SigninAccountResponsePastSubscriptionBilling


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**internal_payment_method** | **object** |  | 
**payment_method_id** | **int** |  | 

## Example

```python
from openplexapi.models.signin_account_response_past_subscription_billing import SigninAccountResponsePastSubscriptionBilling

# TODO update the JSON string below
json = "{}"
# create an instance of SigninAccountResponsePastSubscriptionBilling from a JSON string
signin_account_response_past_subscription_billing_instance = SigninAccountResponsePastSubscriptionBilling.from_json(json)
# print the JSON string representation of the object
print(SigninAccountResponsePastSubscriptionBilling.to_json())

# convert the object into a dict
signin_account_response_past_subscription_billing_dict = signin_account_response_past_subscription_billing_instance.to_dict()
# create an instance of SigninAccountResponsePastSubscriptionBilling from a dict
signin_account_response_past_subscription_billing_from_dict = SigninAccountResponsePastSubscriptionBilling.from_dict(signin_account_response_past_subscription_billing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


