# GeoIPResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**city** | **str** |  | [optional] 
**coordinates** | **str** |  | [optional] 
**country** | **str** |  | [optional] 
**code** | **str** |  | [optional] 
**subdivisions** | **str** |  | [optional] 
**time_zone** | **str** |  | [optional] 
**continent_code** | **str** |  | [optional] 
**postal_code** | **str** |  | [optional] 
**european_union_member** | **bool** |  | [optional] 
**in_privacy_restricted_country** | **bool** |  | [optional] 
**in_privacy_restricted_region** | **bool** |  | [optional] 

## Example

```python
from openplexapi.models.geo_ip_response import GeoIPResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GeoIPResponse from a JSON string
geo_ip_response_instance = GeoIPResponse.from_json(json)
# print the JSON string representation of the object
print(GeoIPResponse.to_json())

# convert the object into a dict
geo_ip_response_dict = geo_ip_response_instance.to_dict()
# create an instance of GeoIPResponse from a dict
geo_ip_response_from_dict = GeoIPResponse.from_dict(geo_ip_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


