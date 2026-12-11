# LibraryLocationsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibraryLocationsResponseMediaContainer**](LibraryLocationsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_locations_response import LibraryLocationsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryLocationsResponse from a JSON string
library_locations_response_instance = LibraryLocationsResponse.from_json(json)
# print the JSON string representation of the object
print(LibraryLocationsResponse.to_json())

# convert the object into a dict
library_locations_response_dict = library_locations_response_instance.to_dict()
# create an instance of LibraryLocationsResponse from a dict
library_locations_response_from_dict = LibraryLocationsResponse.from_dict(library_locations_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


