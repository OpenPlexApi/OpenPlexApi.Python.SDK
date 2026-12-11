# DeviceChannelsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**DeviceChannelsResponseMediaContainer**](DeviceChannelsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.device_channels_response import DeviceChannelsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DeviceChannelsResponse from a JSON string
device_channels_response_instance = DeviceChannelsResponse.from_json(json)
# print the JSON string representation of the object
print(DeviceChannelsResponse.to_json())

# convert the object into a dict
device_channels_response_dict = device_channels_response_instance.to_dict()
# create an instance of DeviceChannelsResponse from a dict
device_channels_response_from_dict = DeviceChannelsResponse.from_dict(device_channels_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


