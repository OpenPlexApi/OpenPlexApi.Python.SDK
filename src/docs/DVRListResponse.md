# DVRListResponse

DVR enumeration response with the Dvr wire casing recorded by MyPlexPlayer. Mutation response casing is verified separately.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**DVRListResponseMediaContainer**](DVRListResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.dvr_list_response import DVRListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DVRListResponse from a JSON string
dvr_list_response_instance = DVRListResponse.from_json(json)
# print the JSON string representation of the object
print(DVRListResponse.to_json())

# convert the object into a dict
dvr_list_response_dict = dvr_list_response_instance.to_dict()
# create an instance of DVRListResponse from a dict
dvr_list_response_from_dict = DVRListResponse.from_dict(dvr_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


