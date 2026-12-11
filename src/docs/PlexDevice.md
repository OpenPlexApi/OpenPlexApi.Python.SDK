# PlexDevice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**access_token** | **str** |  | 
**client_identifier** | **str** |  | 
**connections** | [**List[DeviceConnection]**](DeviceConnection.md) |  | 
**created_at** | **object** |  | 
**device** | **str** |  | [optional] 
**dns_rebinding_protection** | **bool** |  | 
**home** | **bool** |  | 
**https_required** | **bool** |  | 
**last_seen_at** | **object** |  | 
**name** | **str** |  | 
**nat_loopback_supported** | **bool** |  | 
**owned** | **bool** |  | 
**owner_id** | **int** | ownerId is null when the device is owned by the token used to send the request | 
**platform** | **str** |  | [optional] 
**platform_version** | **str** |  | [optional] 
**presence** | **bool** |  | 
**product** | **str** |  | 
**product_version** | **str** |  | 
**provides** | **str** |  | 
**public_address** | **str** |  | 
**public_address_matches** | **bool** |  | 
**relay** | **bool** |  | 
**search_enabled** | **bool** | Whether search is enabled for this resource. Observed in Plex.tv v2 JSON resource discovery on 2026-12-05 for a shared server reporting PMS 1.43.5.11079-b3b13e506. Presence in other resource views is not guaranteed. | [optional] 
**source_title** | **str** |  | 
**synced** | **bool** |  | 

## Example

```python
from openplexapi.models.plex_device import PlexDevice

# TODO update the JSON string below
json = "{}"
# create an instance of PlexDevice from a JSON string
plex_device_instance = PlexDevice.from_json(json)
# print the JSON string representation of the object
print(PlexDevice.to_json())

# convert the object into a dict
plex_device_dict = plex_device_instance.to_dict()
# create an instance of PlexDevice from a dict
plex_device_from_dict = PlexDevice.from_dict(plex_device_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


