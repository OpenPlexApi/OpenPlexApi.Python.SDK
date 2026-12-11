# MetadataAgentProviderGroup

A metadata provider group containing ordered provider group items. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** | Unique numeric identifier for a metadata provider group. | [optional] 
**title** | **str** | Display title of a metadata provider or provider group. | [optional] 
**primary_identifier** | **str** | Identifier assigned to a metadata provider. | [optional] 
**metadata_agent_group_item** | [**List[MetadataAgentProviderGroupItem]**](MetadataAgentProviderGroupItem.md) | Provider group items associated with a metadata provider group. | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_provider_group import MetadataAgentProviderGroup

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentProviderGroup from a JSON string
metadata_agent_provider_group_instance = MetadataAgentProviderGroup.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentProviderGroup.to_json())

# convert the object into a dict
metadata_agent_provider_group_dict = metadata_agent_provider_group_instance.to_dict()
# create an instance of MetadataAgentProviderGroup from a dict
metadata_agent_provider_group_from_dict = MetadataAgentProviderGroup.from_dict(metadata_agent_provider_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


