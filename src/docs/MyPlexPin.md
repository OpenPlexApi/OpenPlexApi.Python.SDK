# MyPlexPin


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**size** | **int** | Size attribute returned with the server-claim PIN. | [optional] 
**code** | **str** | PIN code issued for claiming this server. | [optional] 
**client_id** | **str** | Client identifier associated with the server-claim PIN; the wire name is clientID. | [optional] 

## Example

```python
from openplexapi.models.my_plex_pin import MyPlexPin

# TODO update the JSON string below
json = "{}"
# create an instance of MyPlexPin from a JSON string
my_plex_pin_instance = MyPlexPin.from_json(json)
# print the JSON string representation of the object
print(MyPlexPin.to_json())

# convert the object into a dict
my_plex_pin_dict = my_plex_pin_instance.to_dict()
# create an instance of MyPlexPin from a dict
my_plex_pin_from_dict = MyPlexPin.from_dict(my_plex_pin_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


