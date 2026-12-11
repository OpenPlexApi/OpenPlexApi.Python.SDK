# RootServerInfoResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**RootServerInfoResponseMediaContainer**](RootServerInfoResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.root_server_info_response import RootServerInfoResponse

# TODO update the JSON string below
json = "{}"
# create an instance of RootServerInfoResponse from a JSON string
root_server_info_response_instance = RootServerInfoResponse.from_json(json)
# print the JSON string representation of the object
print(RootServerInfoResponse.to_json())

# convert the object into a dict
root_server_info_response_dict = root_server_info_response_instance.to_dict()
# create an instance of RootServerInfoResponse from a dict
root_server_info_response_from_dict = RootServerInfoResponse.from_dict(root_server_info_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


