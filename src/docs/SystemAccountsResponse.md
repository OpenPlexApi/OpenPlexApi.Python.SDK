# SystemAccountsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SystemAccountsResponseMediaContainer**](SystemAccountsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.system_accounts_response import SystemAccountsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SystemAccountsResponse from a JSON string
system_accounts_response_instance = SystemAccountsResponse.from_json(json)
# print the JSON string representation of the object
print(SystemAccountsResponse.to_json())

# convert the object into a dict
system_accounts_response_dict = system_accounts_response_instance.to_dict()
# create an instance of SystemAccountsResponse from a dict
system_accounts_response_from_dict = SystemAccountsResponse.from_dict(system_accounts_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


