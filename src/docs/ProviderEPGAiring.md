# ProviderEPGAiring


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**begins_at** | **int** | Scheduled airing start, in Unix epoch seconds. | [optional] 
**ends_at** | **int** | Scheduled airing end, in Unix epoch seconds. | [optional] 
**channel_id** | **int** | Numeric channel tag identifier associated with the airing, distinct from channelIdentifier. | [optional] 
**channel_identifier** | **str** | Provider channel identifier used by the lineup and tuning flow. | [optional] 
**channel_vcn** | **str** | Virtual channel number on the airing. Recorded grid values are strings, including dotted numbers. | [optional] 
**channel_title** | **str** | Display title of a television channel. | [optional] 
**channel_call_sign** | **str** |  | [optional] 
**channel_thumb** | **str** |  | [optional] 
**grid_key** | **str** | Grid lookup key advertised for the provider channel. | [optional] 
**protocol** | **str** | Protocol advertised for this airing, for example livetv; no exhaustive set is inferred. | [optional] 
**audio_channels** | **int** |  | [optional] 
**duration** | **int** |  | [optional] 
**video_resolution** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.provider_epg_airing import ProviderEPGAiring

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderEPGAiring from a JSON string
provider_epg_airing_instance = ProviderEPGAiring.from_json(json)
# print the JSON string representation of the object
print(ProviderEPGAiring.to_json())

# convert the object into a dict
provider_epg_airing_dict = provider_epg_airing_instance.to_dict()
# create an instance of ProviderEPGAiring from a dict
provider_epg_airing_from_dict = ProviderEPGAiring.from_dict(provider_epg_airing_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


