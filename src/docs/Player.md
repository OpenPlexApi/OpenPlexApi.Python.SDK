# Player

Information about the player being used for playback

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of the client | [optional] 
**address** | **str** | The remote address | [optional] 
**local** | **bool** | Indicating if the client is playing from the local LAN | [optional] 
**machine_identifier** | **str** | The identifier of the client | [optional] 
**model** | **str** | The model of the client | [optional] 
**platform** | **str** | The platform of the client | [optional] 
**platform_version** | **str** | The platformVersion of the client | [optional] 
**product** | **str** | The product name of the client | [optional] 
**relayed** | **bool** | Indicating if the client is playing over a relay connection | [optional] 
**remote_public_address** | **str** | The client&#39;s public address | [optional] 
**secure** | **bool** | Indicating if the client is playing over HTTPS | [optional] 
**state** | **str** | The client&#39;s last reported state | [optional] 
**user_id** | **int** | The id of the user | [optional] 
**vendor** | **str** | The vendor of the client | [optional] 
**version** | **str** | The version of the client | [optional] 
**device** | **str** | Device reported by the active player. | [optional] 
**profile** | **str** | Playback profile reported by the player. | [optional] 
**playback_id** | **str** | Playback identifier reported by the player; distinct from playbackSessionId. | [optional] 
**playback_session_id** | **str** | Playback session identifier reported by the player; distinct from playbackId. | [optional] 

## Example

```python
from openplexapi.models.player import Player

# TODO update the JSON string below
json = "{}"
# create an instance of Player from a JSON string
player_instance = Player.from_json(json)
# print the JSON string representation of the object
print(Player.to_json())

# convert the object into a dict
player_dict = player_instance.to_dict()
# create an instance of Player from a dict
player_from_dict = Player.from_dict(player_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


