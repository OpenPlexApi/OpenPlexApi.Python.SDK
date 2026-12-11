# EPGCountriesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**EPGCountriesResponseMediaContainer**](EPGCountriesResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.epg_countries_response import EPGCountriesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of EPGCountriesResponse from a JSON string
epg_countries_response_instance = EPGCountriesResponse.from_json(json)
# print the JSON string representation of the object
print(EPGCountriesResponse.to_json())

# convert the object into a dict
epg_countries_response_dict = epg_countries_response_instance.to_dict()
# create an instance of EPGCountriesResponse from a dict
epg_countries_response_from_dict = EPGCountriesResponse.from_dict(epg_countries_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


