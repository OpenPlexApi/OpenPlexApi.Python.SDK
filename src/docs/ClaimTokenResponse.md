# ClaimTokenResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | **str** | The claim token for server authentication | [optional] 

## Example

```python
from openplexapi.models.claim_token_response import ClaimTokenResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ClaimTokenResponse from a JSON string
claim_token_response_instance = ClaimTokenResponse.from_json(json)
# print the JSON string representation of the object
print(ClaimTokenResponse.to_json())

# convert the object into a dict
claim_token_response_dict = claim_token_response_instance.to_dict()
# create an instance of ClaimTokenResponse from a dict
claim_token_response_from_dict = ClaimTokenResponse.from_dict(claim_token_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


