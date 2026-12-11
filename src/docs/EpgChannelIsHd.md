# EpgChannelIsHd

Provider isHd field. Official API1.2.5 declares a boolean but its JSON example contains a string; both forms are retained without a closed string enum. This is separate from the recorded hd field.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.epg_channel_is_hd import EpgChannelIsHd

# TODO update the JSON string below
json = "{}"
# create an instance of EpgChannelIsHd from a JSON string
epg_channel_is_hd_instance = EpgChannelIsHd.from_json(json)
# print the JSON string representation of the object
print(EpgChannelIsHd.to_json())

# convert the object into a dict
epg_channel_is_hd_dict = epg_channel_is_hd_instance.to_dict()
# create an instance of EpgChannelIsHd from a dict
epg_channel_is_hd_from_dict = EpgChannelIsHd.from_dict(epg_channel_is_hd_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


