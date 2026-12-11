# MediaGrabbersResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaGrabbersResponseMediaContainer**](MediaGrabbersResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_grabbers_response import MediaGrabbersResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MediaGrabbersResponse from a JSON string
media_grabbers_response_instance = MediaGrabbersResponse.from_json(json)
# print the JSON string representation of the object
print(MediaGrabbersResponse.to_json())

# convert the object into a dict
media_grabbers_response_dict = media_grabbers_response_instance.to_dict()
# create an instance of MediaGrabbersResponse from a dict
media_grabbers_response_from_dict = MediaGrabbersResponse.from_dict(media_grabbers_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


