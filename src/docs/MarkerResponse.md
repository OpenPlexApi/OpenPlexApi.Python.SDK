# MarkerResponse

MediaContainer response containing a single metadata marker.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MarkerResponseMediaContainer**](MarkerResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.marker_response import MarkerResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MarkerResponse from a JSON string
marker_response_instance = MarkerResponse.from_json(json)
# print the JSON string representation of the object
print(MarkerResponse.to_json())

# convert the object into a dict
marker_response_dict = marker_response_instance.to_dict()
# create an instance of MarkerResponse from a dict
marker_response_from_dict = MarkerResponse.from_dict(marker_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


