# PlexErrorResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**errors** | [**List[ApiErrorItem]**](ApiErrorItem.md) |  | [optional] 

## Example

```python
from openplexapi.models.plex_error_response import PlexErrorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlexErrorResponse from a JSON string
plex_error_response_instance = PlexErrorResponse.from_json(json)
# print the JSON string representation of the object
print(PlexErrorResponse.to_json())

# convert the object into a dict
plex_error_response_dict = plex_error_response_instance.to_dict()
# create an instance of PlexErrorResponse from a dict
plex_error_response_from_dict = PlexErrorResponse.from_dict(plex_error_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


