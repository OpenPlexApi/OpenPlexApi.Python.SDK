# MetadataAgentProvider

Metadata provider installed or registered with this PMS. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Unique numeric identifier for a metadata provider. | [optional] 
**identifier** | **str** | Identifier assigned to a metadata provider. | [optional] 
**title** | **str** | Display title of a metadata provider or provider group. | [optional] 
**uri** | **str** | URI associated with a metadata provider. | [optional] 
**agent_type** | [**MetadataAgentProviderAgentType**](MetadataAgentProviderAgentType.md) |  | [optional] 
**metadata_type** | [**List[MetadataAgentType]**](MetadataAgentType.md) | Metadata types supported by a provider. | [optional] 
**online** | **bool** | Whether the metadata provider is online. | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_provider import MetadataAgentProvider

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentProvider from a JSON string
metadata_agent_provider_instance = MetadataAgentProvider.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentProvider.to_json())

# convert the object into a dict
metadata_agent_provider_dict = metadata_agent_provider_instance.to_dict()
# create an instance of MetadataAgentProvider from a dict
metadata_agent_provider_from_dict = MetadataAgentProvider.from_dict(metadata_agent_provider_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


