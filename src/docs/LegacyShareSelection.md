# LegacyShareSelection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**library_section_ids** | **List[int]** | Identifiers of library sections selected for the share. | [optional] 
**invited_email** | **str** | Username or email identifying the account invited to Plex Home. | [optional] 
**invited_id** | [**SharingInvitedId**](SharingInvitedId.md) |  | [optional] 

## Example

```python
from openplexapi.models.legacy_share_selection import LegacyShareSelection

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyShareSelection from a JSON string
legacy_share_selection_instance = LegacyShareSelection.from_json(json)
# print the JSON string representation of the object
print(LegacyShareSelection.to_json())

# convert the object into a dict
legacy_share_selection_dict = legacy_share_selection_instance.to_dict()
# create an instance of LegacyShareSelection from a dict
legacy_share_selection_from_dict = LegacyShareSelection.from_dict(legacy_share_selection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


