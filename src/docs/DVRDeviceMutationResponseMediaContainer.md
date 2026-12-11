# DVRDeviceMutationResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**status** | **int** | A status indicator. If present and non-zero, indicates an error. | [optional] 
**message** | **str** | Message associated with the container status, typically describing an error. | [optional] 
**dvr** | [**List[DVR]**](DVR.md) |  | [optional] 

## Example

```python
from openplexapi.models.dvr_device_mutation_response_media_container import DVRDeviceMutationResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of DVRDeviceMutationResponseMediaContainer from a JSON string
dvr_device_mutation_response_media_container_instance = DVRDeviceMutationResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(DVRDeviceMutationResponseMediaContainer.to_json())

# convert the object into a dict
dvr_device_mutation_response_media_container_dict = dvr_device_mutation_response_media_container_instance.to_dict()
# create an instance of DVRDeviceMutationResponseMediaContainer from a dict
dvr_device_mutation_response_media_container_from_dict = DVRDeviceMutationResponseMediaContainer.from_dict(dvr_device_mutation_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


