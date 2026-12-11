# MyPlexPinResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pin** | [**MyPlexPin**](MyPlexPin.md) |  | [optional] 

## Example

```python
from openplexapi.models.my_plex_pin_response import MyPlexPinResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MyPlexPinResponse from a JSON string
my_plex_pin_response_instance = MyPlexPinResponse.from_json(json)
# print the JSON string representation of the object
print(MyPlexPinResponse.to_json())

# convert the object into a dict
my_plex_pin_response_dict = my_plex_pin_response_instance.to_dict()
# create an instance of MyPlexPinResponse from a dict
my_plex_pin_response_from_dict = MyPlexPinResponse.from_dict(my_plex_pin_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


