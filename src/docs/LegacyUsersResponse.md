# LegacyUsersResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LegacyUsersResponseMediaContainer**](LegacyUsersResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.legacy_users_response import LegacyUsersResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyUsersResponse from a JSON string
legacy_users_response_instance = LegacyUsersResponse.from_json(json)
# print the JSON string representation of the object
print(LegacyUsersResponse.to_json())

# convert the object into a dict
legacy_users_response_dict = legacy_users_response_instance.to_dict()
# create an instance of LegacyUsersResponse from a dict
legacy_users_response_from_dict = LegacyUsersResponse.from_dict(legacy_users_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


