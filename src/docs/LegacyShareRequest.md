# LegacyShareRequest

JSON request used by Python PlexAPI 2423fbfff7cb293b58dc2007806dfdeb3233e2bd for the legacy server-sharing operation. Select the recipient using invited_email or invited_id inside shared_server. Sharing settings can be omitted when assigning sections to an existing user.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**server_id** | **str** | Machine identifier of the Plex Media Server being shared. | [optional] 
**shared_server** | [**LegacyShareSelection**](LegacyShareSelection.md) |  | [optional] 
**sharing_settings** | [**LegacySharingSettings**](LegacySharingSettings.md) |  | [optional] 

## Example

```python
from openplexapi.models.legacy_share_request import LegacyShareRequest

# TODO update the JSON string below
json = "{}"
# create an instance of LegacyShareRequest from a JSON string
legacy_share_request_instance = LegacyShareRequest.from_json(json)
# print the JSON string representation of the object
print(LegacyShareRequest.to_json())

# convert the object into a dict
legacy_share_request_dict = legacy_share_request_instance.to_dict()
# create an instance of LegacyShareRequest from a dict
legacy_share_request_from_dict = LegacyShareRequest.from_dict(legacy_share_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


