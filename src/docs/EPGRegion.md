# EPGRegion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**key** | **str** |  | [optional] 
**national** | **bool** |  | [optional] 

## Example

```python
from openplexapi.models.epg_region import EPGRegion

# TODO update the JSON string below
json = "{}"
# create an instance of EPGRegion from a JSON string
epg_region_instance = EPGRegion.from_json(json)
# print the JSON string representation of the object
print(EPGRegion.to_json())

# convert the object into a dict
epg_region_dict = epg_region_instance.to_dict()
# create an instance of EPGRegion from a dict
epg_region_from_dict = EPGRegion.from_dict(epg_region_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


