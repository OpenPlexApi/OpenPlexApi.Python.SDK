# EpgChannelVcn

Virtual channel number. Recorded provider JSON contains both strings and numbers; dotted channel values must not be coerced to integers.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.epg_channel_vcn import EpgChannelVcn

# TODO update the JSON string below
json = "{}"
# create an instance of EpgChannelVcn from a JSON string
epg_channel_vcn_instance = EpgChannelVcn.from_json(json)
# print the JSON string representation of the object
print(EpgChannelVcn.to_json())

# convert the object into a dict
epg_channel_vcn_dict = epg_channel_vcn_instance.to_dict()
# create an instance of EpgChannelVcn from a dict
epg_channel_vcn_from_dict = EpgChannelVcn.from_dict(epg_channel_vcn_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


