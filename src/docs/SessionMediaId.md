# SessionMediaId

Media identifier in an active session. Quoted IDs are corroborated by the pinned session consumer and fixture; numeric IDs remain accepted.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.session_media_id import SessionMediaId

# TODO update the JSON string below
json = "{}"
# create an instance of SessionMediaId from a JSON string
session_media_id_instance = SessionMediaId.from_json(json)
# print the JSON string representation of the object
print(SessionMediaId.to_json())

# convert the object into a dict
session_media_id_dict = session_media_id_instance.to_dict()
# create an instance of SessionMediaId from a dict
session_media_id_from_dict = SessionMediaId.from_dict(session_media_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


