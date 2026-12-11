# MyPlexStatusResponse

PMS MyPlex sign-in and remote-access status, documented in the official PMS API 1.2.5 reference. This is not a Plex.tv account profile or claim-token issuance response.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**my_plex** | [**MyPlexStatus**](MyPlexStatus.md) |  | [optional] 

## Example

```python
from openplexapi.models.my_plex_status_response import MyPlexStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MyPlexStatusResponse from a JSON string
my_plex_status_response_instance = MyPlexStatusResponse.from_json(json)
# print the JSON string representation of the object
print(MyPlexStatusResponse.to_json())

# convert the object into a dict
my_plex_status_response_dict = my_plex_status_response_instance.to_dict()
# create an instance of MyPlexStatusResponse from a dict
my_plex_status_response_from_dict = MyPlexStatusResponse.from_dict(my_plex_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


