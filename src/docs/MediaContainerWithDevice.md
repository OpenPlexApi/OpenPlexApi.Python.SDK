# MediaContainerWithDevice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithDeviceMediaContainer**](MediaContainerWithDeviceMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_device import MediaContainerWithDevice

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithDevice from a JSON string
media_container_with_device_instance = MediaContainerWithDevice.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithDevice.to_json())

# convert the object into a dict
media_container_with_device_dict = media_container_with_device_instance.to_dict()
# create an instance of MediaContainerWithDevice from a dict
media_container_with_device_from_dict = MediaContainerWithDevice.from_dict(media_container_with_device_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


