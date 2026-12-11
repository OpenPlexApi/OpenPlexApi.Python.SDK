# ProviderEPGChannelsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ProviderEPGChannelsResponseMediaContainer**](ProviderEPGChannelsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.provider_epg_channels_response import ProviderEPGChannelsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderEPGChannelsResponse from a JSON string
provider_epg_channels_response_instance = ProviderEPGChannelsResponse.from_json(json)
# print the JSON string representation of the object
print(ProviderEPGChannelsResponse.to_json())

# convert the object into a dict
provider_epg_channels_response_dict = provider_epg_channels_response_instance.to_dict()
# create an instance of ProviderEPGChannelsResponse from a dict
provider_epg_channels_response_from_dict = ProviderEPGChannelsResponse.from_dict(provider_epg_channels_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


