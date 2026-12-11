# ProviderEPGGridResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**size** | [**GridSize**](GridSize.md) |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**metadata** | [**List[ProviderEPGProgramme]**](ProviderEPGProgramme.md) |  | [optional] 

## Example

```python
from openplexapi.models.provider_epg_grid_response_media_container import ProviderEPGGridResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderEPGGridResponseMediaContainer from a JSON string
provider_epg_grid_response_media_container_instance = ProviderEPGGridResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(ProviderEPGGridResponseMediaContainer.to_json())

# convert the object into a dict
provider_epg_grid_response_media_container_dict = provider_epg_grid_response_media_container_instance.to_dict()
# create an instance of ProviderEPGGridResponseMediaContainer from a dict
provider_epg_grid_response_media_container_from_dict = ProviderEPGGridResponseMediaContainer.from_dict(provider_epg_grid_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


