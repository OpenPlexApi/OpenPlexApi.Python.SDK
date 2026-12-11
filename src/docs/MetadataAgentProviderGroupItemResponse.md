# MetadataAgentProviderGroupItemResponse

Metadata provider group item response envelope.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MetadataAgentProviderGroupItemResponseMediaContainer**](MetadataAgentProviderGroupItemResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_provider_group_item_response import MetadataAgentProviderGroupItemResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentProviderGroupItemResponse from a JSON string
metadata_agent_provider_group_item_response_instance = MetadataAgentProviderGroupItemResponse.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentProviderGroupItemResponse.to_json())

# convert the object into a dict
metadata_agent_provider_group_item_response_dict = metadata_agent_provider_group_item_response_instance.to_dict()
# create an instance of MetadataAgentProviderGroupItemResponse from a dict
metadata_agent_provider_group_item_response_from_dict = MetadataAgentProviderGroupItemResponse.from_dict(metadata_agent_provider_group_item_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


