# ProviderAction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Identifier of an action advertised by the provider. | [optional] 
**key** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.provider_action import ProviderAction

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderAction from a JSON string
provider_action_instance = ProviderAction.from_json(json)
# print the JSON string representation of the object
print(ProviderAction.to_json())

# convert the object into a dict
provider_action_dict = provider_action_instance.to_dict()
# create an instance of ProviderAction from a dict
provider_action_from_dict = ProviderAction.from_dict(provider_action_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


