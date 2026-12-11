# MetadataAgentProviderGroupResponse

Metadata provider group response envelope.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MetadataAgentProviderGroupResponseMediaContainer**](MetadataAgentProviderGroupResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_provider_group_response import MetadataAgentProviderGroupResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentProviderGroupResponse from a JSON string
metadata_agent_provider_group_response_instance = MetadataAgentProviderGroupResponse.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentProviderGroupResponse.to_json())

# convert the object into a dict
metadata_agent_provider_group_response_dict = metadata_agent_provider_group_response_instance.to_dict()
# create an instance of MetadataAgentProviderGroupResponse from a dict
metadata_agent_provider_group_response_from_dict = MetadataAgentProviderGroupResponse.from_dict(metadata_agent_provider_group_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


