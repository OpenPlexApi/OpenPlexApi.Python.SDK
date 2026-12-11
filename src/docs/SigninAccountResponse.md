# SigninAccountResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of the account (username or friendly name) | 
**ads_consent** | **bool** | Unknown | [optional] 
**ads_consent_reminder_at** | **int** | Ads consent reminder time in Unix seconds, or null. | [optional] 
**ads_consent_set_at** | **int** | Time ads consent was set, in Unix seconds, or null. | [optional] 
**anonymous** | **bool** | Unknown | [optional] [default to False]
**attribution_partner** | **str** |  | [optional] 
**auth_token** | **str** | The account token | 
**backup_codes_created** | **bool** | If the two-factor authentication backup codes have been created | [optional] [default to False]
**confirmed** | **bool** | If the account has been confirmed | [optional] [default to False]
**country** | **str** | The account country | [optional] 
**email** | **str** | The account email address | 
**email_only_auth** | **bool** | If login with email only is enabled | [optional] [default to False]
**entitlements** | **List[str]** | List of devices your allowed to use with this account | [optional] 
**experimental_features** | **bool** | If experimental features are enabled | [optional] [default to False]
**friendly_name** | **str** | Your account full name | 
**guest** | **bool** | If the account is a Plex Home guest user | [optional] [default to False]
**has_password** | **bool** | If the account has a password | [default to True]
**home** | **bool** | If the account is a Plex Home user | [optional] [default to False]
**home_admin** | **bool** | If the account is the Plex Home admin | [optional] [default to False]
**home_size** | **int** | The number of accounts in the Plex Home | [optional] 
**id** | **int** | The Plex account ID | 
**joined_at** | **int** | Unix epoch datetime in seconds | 
**locale** | **str** | The account locale | [optional] 
**mailing_list_active** | **bool** | If you are subscribed to the Plex newsletter | [optional] [default to False]
**mailing_list_status** | [**UserPlexAccountMailingListStatus**](UserPlexAccountMailingListStatus.md) |  | [optional] 
**max_home_size** | **int** | The maximum number of accounts allowed in the Plex Home | [optional] 
**pin** | **str** | [Might be removed] The hashed Plex Home PIN | [optional] 
**profile** | [**UserProfile**](UserProfile.md) |  | [optional] 
**protected** | **bool** | If the account has a Plex Home PIN enabled | [optional] [default to False]
**remember_expires_at** | **int** | Unix epoch datetime in seconds | [optional] 
**restricted** | **bool** | If the account is a Plex Home managed user | [optional] [default to False]
**roles** | **List[str]** | [Might be removed] List of account roles. Plexpass membership listed here | [optional] 
**scrobble_types** | **str** | Unknown | [optional] 
**services** | [**List[AccountService]**](AccountService.md) |  | [optional] 
**subscription** | [**UserPlexAccountSubscription**](UserPlexAccountSubscription.md) |  | [optional] 
**subscription_description** | **str** | Description of the Plex Pass subscription | [optional] 
**subscriptions** | [**List[UserPlexAccountSubscriptionListItem]**](UserPlexAccountSubscriptionListItem.md) |  | [optional] 
**thumb** | **str** | URL of the account thumbnail | [optional] 
**two_factor_enabled** | **bool** | If two-factor authentication is enabled | [default to False]
**username** | **str** | The account username | 
**uuid** | **str** | The account UUID | 
**past_subscriptions** | [**List[SigninAccountResponsePastSubscription]**](SigninAccountResponsePastSubscription.md) |  | 
**trials** | **List[object]** |  | 

## Example

```python
from openplexapi.models.signin_account_response import SigninAccountResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SigninAccountResponse from a JSON string
signin_account_response_instance = SigninAccountResponse.from_json(json)
# print the JSON string representation of the object
print(SigninAccountResponse.to_json())

# convert the object into a dict
signin_account_response_dict = signin_account_response_instance.to_dict()
# create an instance of SigninAccountResponse from a dict
signin_account_response_from_dict = SigninAccountResponse.from_dict(signin_account_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


