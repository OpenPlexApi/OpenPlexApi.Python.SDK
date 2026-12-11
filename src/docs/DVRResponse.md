# DVRResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ServerDvrResponseMediaContainer**](ServerDvrResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.dvr_response import DVRResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DVRResponse from a JSON string
dvr_response_instance = DVRResponse.from_json(json)
# print the JSON string representation of the object
print(DVRResponse.to_json())

# convert the object into a dict
dvr_response_dict = dvr_response_instance.to_dict()
# create an instance of DVRResponse from a dict
dvr_response_from_dict = DVRResponse.from_dict(dvr_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


