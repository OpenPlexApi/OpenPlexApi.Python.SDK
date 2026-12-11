# EPGCountry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**example** | **str** |  | [optional] 
**code** | **str** | Three letter code | [optional] 
**flavor** | [**ServerEpgCountryFlavor**](ServerEpgCountryFlavor.md) |  | [optional] 
**key** | **str** |  | [optional] 
**language** | **str** | Three letter language code | [optional] 
**language_title** | **str** | The title of the language | [optional] 

## Example

```python
from openplexapi.models.epg_country import EPGCountry

# TODO update the JSON string below
json = "{}"
# create an instance of EPGCountry from a JSON string
epg_country_instance = EPGCountry.from_json(json)
# print the JSON string representation of the object
print(EPGCountry.to_json())

# convert the object into a dict
epg_country_dict = epg_country_instance.to_dict()
# create an instance of EPGCountry from a dict
epg_country_from_dict = EPGCountry.from_dict(epg_country_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


