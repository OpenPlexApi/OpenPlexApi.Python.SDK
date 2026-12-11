# MetadataTopUsersResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MetadataTopUsersResponseMediaContainer**](MetadataTopUsersResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.metadata_top_users_response import MetadataTopUsersResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataTopUsersResponse from a JSON string
metadata_top_users_response_instance = MetadataTopUsersResponse.from_json(json)
# print the JSON string representation of the object
print(MetadataTopUsersResponse.to_json())

# convert the object into a dict
metadata_top_users_response_dict = metadata_top_users_response_instance.to_dict()
# create an instance of MetadataTopUsersResponse from a dict
metadata_top_users_response_from_dict = MetadataTopUsersResponse.from_dict(metadata_top_users_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


