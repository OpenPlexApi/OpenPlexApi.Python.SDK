# UserPlexAccountSubscriptionListItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**active** | **bool** | If the account&#39;s Plex Pass subscription is active | [optional] 
**features** | **List[str]** | List of features allowed on your Plex Pass subscription | [optional] 
**payment_service** | **str** | Payment service used for your Plex Pass subscription | [optional] 
**plan** | **str** | Name of Plex Pass subscription plan | [optional] 
**status** | [**AccountListSubscriptionStatus**](AccountListSubscriptionStatus.md) |  | [optional] 
**subscribed_at** | **str** | Date the account subscribed to Plex Pass | [optional] 

## Example

```python
from openplexapi.models.user_plex_account_subscription_list_item import UserPlexAccountSubscriptionListItem

# TODO update the JSON string below
json = "{}"
# create an instance of UserPlexAccountSubscriptionListItem from a JSON string
user_plex_account_subscription_list_item_instance = UserPlexAccountSubscriptionListItem.from_json(json)
# print the JSON string representation of the object
print(UserPlexAccountSubscriptionListItem.to_json())

# convert the object into a dict
user_plex_account_subscription_list_item_dict = user_plex_account_subscription_list_item_instance.to_dict()
# create an instance of UserPlexAccountSubscriptionListItem from a dict
user_plex_account_subscription_list_item_from_dict = UserPlexAccountSubscriptionListItem.from_dict(user_plex_account_subscription_list_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


