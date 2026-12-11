# SharingInvitedId

Account identifier of an existing or newly created Home user. The pinned consumer passes either an integer user ID or a string read from the XML creation response.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.sharing_invited_id import SharingInvitedId

# TODO update the JSON string below
json = "{}"
# create an instance of SharingInvitedId from a JSON string
sharing_invited_id_instance = SharingInvitedId.from_json(json)
# print the JSON string representation of the object
print(SharingInvitedId.to_json())

# convert the object into a dict
sharing_invited_id_dict = sharing_invited_id_instance.to_dict()
# create an instance of SharingInvitedId from a dict
sharing_invited_id_from_dict = SharingInvitedId.from_dict(sharing_invited_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


