# TransientTokenResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**TransientTokenResponseMediaContainer**](TransientTokenResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.transient_token_response import TransientTokenResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TransientTokenResponse from a JSON string
transient_token_response_instance = TransientTokenResponse.from_json(json)
# print the JSON string representation of the object
print(TransientTokenResponse.to_json())

# convert the object into a dict
transient_token_response_dict = transient_token_response_instance.to_dict()
# create an instance of TransientTokenResponse from a dict
transient_token_response_from_dict = TransientTokenResponse.from_dict(transient_token_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


