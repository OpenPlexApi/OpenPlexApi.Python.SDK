# ProviderGridChannelFilter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | [optional] 
**title** | **str** | Human-readable provider title. | [optional] 
**genre_rating_key** | **str** | Genre identifier selected by the advertised grid channel filter. | [optional] 

## Example

```python
from openplexapi.models.provider_grid_channel_filter import ProviderGridChannelFilter

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderGridChannelFilter from a JSON string
provider_grid_channel_filter_instance = ProviderGridChannelFilter.from_json(json)
# print the JSON string representation of the object
print(ProviderGridChannelFilter.to_json())

# convert the object into a dict
provider_grid_channel_filter_dict = provider_grid_channel_filter_instance.to_dict()
# create an instance of ProviderGridChannelFilter from a dict
provider_grid_channel_filter_from_dict = ProviderGridChannelFilter.from_dict(provider_grid_channel_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


