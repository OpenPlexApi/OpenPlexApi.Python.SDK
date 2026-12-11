# MyPlexError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** | Error text reported in the server&#39;s MyPlex status. | [optional] 

## Example

```python
from openplexapi.models.my_plex_error import MyPlexError

# TODO update the JSON string below
json = "{}"
# create an instance of MyPlexError from a JSON string
my_plex_error_instance = MyPlexError.from_json(json)
# print the JSON string representation of the object
print(MyPlexError.to_json())

# convert the object into a dict
my_plex_error_dict = my_plex_error_instance.to_dict()
# create an instance of MyPlexError from a dict
my_plex_error_from_dict = MyPlexError.from_dict(my_plex_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


