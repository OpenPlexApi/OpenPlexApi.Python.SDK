# ProviderEPGChannel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Provider channel identifier used by the lineup and tuning flow. | [optional] 
**grid_key** | **str** | Grid lookup key advertised for the provider channel. | [optional] 
**vcn** | [**EpgChannelVcn**](EpgChannelVcn.md) |  | [optional] 
**hd** | **bool** |  | [optional] 
**is_hd** | [**EpgChannelIsHd**](EpgChannelIsHd.md) |  | [optional] 
**thumb** | **str** | Channel thumbnail reference, or null when the recorded provider supplies no image. | [optional] 
**title** | **str** | Display title of a television channel. | [optional] 
**call_sign** | **str** |  | [optional] 
**language** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.provider_epg_channel import ProviderEPGChannel

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderEPGChannel from a JSON string
provider_epg_channel_instance = ProviderEPGChannel.from_json(json)
# print the JSON string representation of the object
print(ProviderEPGChannel.to_json())

# convert the object into a dict
provider_epg_channel_dict = provider_epg_channel_instance.to_dict()
# create an instance of ProviderEPGChannel from a dict
provider_epg_channel_from_dict = ProviderEPGChannel.from_dict(provider_epg_channel_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


