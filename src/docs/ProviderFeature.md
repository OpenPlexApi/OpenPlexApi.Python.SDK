# ProviderFeature

A feature supported by a media provider.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Human-readable feature title. | [optional] 
**type** | **str** | Feature type. | [optional] 
**key** | **str** | Request path for the feature, such as /library/sections or /hubs/search (PMS API 1.2.5). This is not the feature type discriminator. | [optional] 
**directory** | [**List[ProviderDirectory]**](ProviderDirectory.md) |  | [optional] 
**flavor** | **str** | Variant advertised by a provider feature, such as universal, download or record. These examples are not an exhaustive set. | [optional] 
**scrobble_key** | **str** |  | [optional] 
**unscrobble_key** | **str** |  | [optional] 
**action** | [**List[ProviderAction]**](ProviderAction.md) |  | [optional] 
**grid_channel_filter** | [**List[ProviderGridChannelFilter]**](ProviderGridChannelFilter.md) |  | [optional] 

## Example

```python
from openplexapi.models.provider_feature import ProviderFeature

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderFeature from a JSON string
provider_feature_instance = ProviderFeature.from_json(json)
# print the JSON string representation of the object
print(ProviderFeature.to_json())

# convert the object into a dict
provider_feature_dict = provider_feature_instance.to_dict()
# create an instance of ProviderFeature from a dict
provider_feature_from_dict = ProviderFeature.from_dict(provider_feature_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


