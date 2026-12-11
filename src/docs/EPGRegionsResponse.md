# EPGRegionsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**EPGRegionsResponseMediaContainer**](EPGRegionsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.epg_regions_response import EPGRegionsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of EPGRegionsResponse from a JSON string
epg_regions_response_instance = EPGRegionsResponse.from_json(json)
# print the JSON string representation of the object
print(EPGRegionsResponse.to_json())

# convert the object into a dict
epg_regions_response_dict = epg_regions_response_instance.to_dict()
# create an instance of EPGRegionsResponse from a dict
epg_regions_response_from_dict = EPGRegionsResponse.from_dict(epg_regions_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


