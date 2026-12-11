# MetadataAgentProviderResponse

Metadata provider response envelope.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MetadataAgentProviderResponseMediaContainer**](MetadataAgentProviderResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_provider_response import MetadataAgentProviderResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentProviderResponse from a JSON string
metadata_agent_provider_response_instance = MetadataAgentProviderResponse.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentProviderResponse.to_json())

# convert the object into a dict
metadata_agent_provider_response_dict = metadata_agent_provider_response_instance.to_dict()
# create an instance of MetadataAgentProviderResponse from a dict
metadata_agent_provider_response_from_dict = MetadataAgentProviderResponse.from_dict(metadata_agent_provider_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


