# StreamUserID

ID of the user who added the subtitle, encoded as an integer or a numeric string.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.stream_user_id import StreamUserID

# TODO update the JSON string below
json = "{}"
# create an instance of StreamUserID from a JSON string
stream_user_id_instance = StreamUserID.from_json(json)
# print the JSON string representation of the object
print(StreamUserID.to_json())

# convert the object into a dict
stream_user_id_dict = stream_user_id_instance.to_dict()
# create an instance of StreamUserID from a dict
stream_user_id_from_dict = StreamUserID.from_dict(stream_user_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


