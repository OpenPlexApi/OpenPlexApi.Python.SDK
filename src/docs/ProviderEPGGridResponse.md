# ProviderEPGGridResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ProviderEPGGridResponseMediaContainer**](ProviderEPGGridResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.provider_epg_grid_response import ProviderEPGGridResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderEPGGridResponse from a JSON string
provider_epg_grid_response_instance = ProviderEPGGridResponse.from_json(json)
# print the JSON string representation of the object
print(ProviderEPGGridResponse.to_json())

# convert the object into a dict
provider_epg_grid_response_dict = provider_epg_grid_response_instance.to_dict()
# create an instance of ProviderEPGGridResponse from a dict
provider_epg_grid_response_from_dict = ProviderEPGGridResponse.from_dict(provider_epg_grid_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


