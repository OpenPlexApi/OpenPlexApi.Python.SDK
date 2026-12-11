# Jwk

JSON Web Key for device authentication

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alg** | **str** |  | [optional] 
**use** | **str** |  | [optional] 
**crv** | **str** |  | [optional] 
**kid** | **str** |  | [optional] 
**kty** | **str** |  | [optional] 
**x** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.jwk import Jwk

# TODO update the JSON string below
json = "{}"
# create an instance of Jwk from a JSON string
jwk_instance = Jwk.from_json(json)
# print the JSON string representation of the object
print(Jwk.to_json())

# convert the object into a dict
jwk_dict = jwk_instance.to_dict()
# create an instance of Jwk from a dict
jwk_from_dict = Jwk.from_dict(jwk_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


