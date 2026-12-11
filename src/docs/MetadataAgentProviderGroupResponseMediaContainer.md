# MetadataAgentProviderGroupResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**metadata_agent_provider_group** | [**List[MetadataAgentProviderGroup]**](MetadataAgentProviderGroup.md) |  | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_provider_group_response_media_container import MetadataAgentProviderGroupResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentProviderGroupResponseMediaContainer from a JSON string
metadata_agent_provider_group_response_media_container_instance = MetadataAgentProviderGroupResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentProviderGroupResponseMediaContainer.to_json())

# convert the object into a dict
metadata_agent_provider_group_response_media_container_dict = metadata_agent_provider_group_response_media_container_instance.to_dict()
# create an instance of MetadataAgentProviderGroupResponseMediaContainer from a dict
metadata_agent_provider_group_response_media_container_from_dict = MetadataAgentProviderGroupResponseMediaContainer.from_dict(metadata_agent_provider_group_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


