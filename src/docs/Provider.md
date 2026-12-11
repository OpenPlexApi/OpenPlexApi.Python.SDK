# Provider

A media provider registered with the PMS.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | Human-readable provider title. | [optional] 
**identifier** | **str** | Unique provider identifier. | [optional] 
**protocols** | **str** | Provider protocols value, observed as a string in the official PMS API 1.2.5 example. | [optional] 
**types** | **str** | Content types provided. | [optional] 
**feature** | [**List[ProviderFeature]**](ProviderFeature.md) |  | [optional] 
**id** | **int** | Numeric identifier of a media provider in discovery, when supplied. Distinct from metadata-agent provider management IDs. | [optional] 
**parent_id** | **int** | Parent identifier reported by the discovered media provider. | [optional] 
**provider_identifier** | **str** | Provider identifier reported alongside the discovery record&#39;s identifier. | [optional] 
**epg_source** | **str** | EPG source advertised by the discovered media provider. | [optional] 
**friendly_name** | **str** | Friendly name advertised by the discovered media provider. | [optional] 

## Example

```python
from openplexapi.models.provider import Provider

# TODO update the JSON string below
json = "{}"
# create an instance of Provider from a JSON string
provider_instance = Provider.from_json(json)
# print the JSON string representation of the object
print(Provider.to_json())

# convert the object into a dict
provider_dict = provider_instance.to_dict()
# create an instance of Provider from a dict
provider_from_dict = Provider.from_dict(provider_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


