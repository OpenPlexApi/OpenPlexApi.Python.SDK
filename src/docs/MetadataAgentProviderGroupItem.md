# MetadataAgentProviderGroupItem

An item linking a metadata provider to a metadata provider group. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Unique numeric identifier for a provider group item. | [optional] 
**metadata_agent_provider_group_id** | **int** | Unique numeric identifier for a metadata provider group. | [optional] 
**metadata_agent_provider_id** | **int** | Unique numeric identifier for a metadata provider. | [optional] 
**order** | **float** | Position of a provider group item in the group. | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_provider_group_item import MetadataAgentProviderGroupItem

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentProviderGroupItem from a JSON string
metadata_agent_provider_group_item_instance = MetadataAgentProviderGroupItem.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentProviderGroupItem.to_json())

# convert the object into a dict
metadata_agent_provider_group_item_dict = metadata_agent_provider_group_item_instance.to_dict()
# create an instance of MetadataAgentProviderGroupItem from a dict
metadata_agent_provider_group_item_from_dict = MetadataAgentProviderGroupItem.from_dict(metadata_agent_provider_group_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


