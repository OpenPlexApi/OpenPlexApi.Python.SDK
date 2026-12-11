# MetadataAgentType

Metadata type supported by a provider. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **int** | Numeric metadata type supported by a provider. | [optional] 

## Example

```python
from openplexapi.models.metadata_agent_type import MetadataAgentType

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataAgentType from a JSON string
metadata_agent_type_instance = MetadataAgentType.from_json(json)
# print the JSON string representation of the object
print(MetadataAgentType.to_json())

# convert the object into a dict
metadata_agent_type_dict = metadata_agent_type_instance.to_dict()
# create an instance of MetadataAgentType from a dict
metadata_agent_type_from_dict = MetadataAgentType.from_dict(metadata_agent_type_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


