# IdentityResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**IdentityResponseMediaContainer**](IdentityResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.identity_response import IdentityResponse

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityResponse from a JSON string
identity_response_instance = IdentityResponse.from_json(json)
# print the JSON string representation of the object
print(IdentityResponse.to_json())

# convert the object into a dict
identity_response_dict = identity_response_instance.to_dict()
# create an instance of IdentityResponse from a dict
identity_response_from_dict = IdentityResponse.from_dict(identity_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


