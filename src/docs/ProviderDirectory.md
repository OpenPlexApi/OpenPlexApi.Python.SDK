# ProviderDirectory

Sparse directory within a media-provider content feature; not a full library-section response.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Provider directory identifier, decoded as a JSON string by the pinned consumer. | [optional] 
**title** | **str** | Human-readable provider title. | [optional] 
**type** | **str** | Feature type. | [optional] 
**key** | **str** |  | [optional] 
**duration_total** | **int** | Total library duration in milliseconds when requested with includeStorage. | [optional] 
**storage_total** | **int** | Total library storage in bytes when requested with includeStorage. | [optional] 
**agent** | **str** |  | [optional] 
**language** | **str** |  | [optional] 
**refreshing** | **bool** | Indicates whether this section is currently scanning | [optional] 
**scanner** | **str** |  | [optional] 
**uuid** | **str** | UUID identifying the library section. | [optional] 
**scanned_at** | **int** | Unix epoch datetime in seconds | [optional] 
**hub_key** | **str** |  | [optional] 
**icon** | **str** | Icon reference advertised for the provider directory. | [optional] 
**pivot** | [**List[DirectoryPivot]**](DirectoryPivot.md) |  | [optional] 

## Example

```python
from openplexapi.models.provider_directory import ProviderDirectory

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderDirectory from a JSON string
provider_directory_instance = ProviderDirectory.from_json(json)
# print the JSON string representation of the object
print(ProviderDirectory.to_json())

# convert the object into a dict
provider_directory_dict = provider_directory_instance.to_dict()
# create an instance of ProviderDirectory from a dict
provider_directory_from_dict = ProviderDirectory.from_dict(provider_directory_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


