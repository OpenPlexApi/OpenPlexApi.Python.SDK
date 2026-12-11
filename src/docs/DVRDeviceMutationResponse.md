# DVRDeviceMutationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**DVRDeviceMutationResponseMediaContainer**](DVRDeviceMutationResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.dvr_device_mutation_response import DVRDeviceMutationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DVRDeviceMutationResponse from a JSON string
dvr_device_mutation_response_instance = DVRDeviceMutationResponse.from_json(json)
# print the JSON string representation of the object
print(DVRDeviceMutationResponse.to_json())

# convert the object into a dict
dvr_device_mutation_response_dict = dvr_device_mutation_response_instance.to_dict()
# create an instance of DVRDeviceMutationResponse from a dict
dvr_device_mutation_response_from_dict = DVRDeviceMutationResponse.from_dict(dvr_device_mutation_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


