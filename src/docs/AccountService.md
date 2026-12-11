# AccountService


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**endpoint** | **str** |  | 
**identifier** | **str** |  | 
**secret** | **str** |  | 
**status** | [**UserPlexAccountServicesStatus**](UserPlexAccountServicesStatus.md) |  | 
**token** | **str** |  | 

## Example

```python
from openplexapi.models.account_service import AccountService

# TODO update the JSON string below
json = "{}"
# create an instance of AccountService from a JSON string
account_service_instance = AccountService.from_json(json)
# print the JSON string representation of the object
print(AccountService.to_json())

# convert the object into a dict
account_service_dict = account_service_instance.to_dict()
# create an instance of AccountService from a dict
account_service_from_dict = AccountService.from_dict(account_service_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


