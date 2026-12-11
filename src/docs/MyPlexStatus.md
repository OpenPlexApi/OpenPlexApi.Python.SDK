# MyPlexStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**username** | **str** | Account name reported by the server&#39;s MyPlex status. | [optional] 
**sign_in_state** | **str** | Server sign-in state reported by PMS. The documented signed-in value is ok; other states are not excluded. | [optional] 
**mapping_state** | **str** | Remote-access mapping state. A mapped value alone does not confirm external reachability. | [optional] 
**mapping_error** | **str** | Mapping error text; empty when no mapping error is reported. | [optional] 
**reachability_pending** | **bool** | Whether Plex is still checking reachability after the mapping was established. Added in PMS API 1.2.4; mapped with no error is not confirmed reachable until this is false. | [optional] 
**public_address** | **str** | Public address of the server&#39;s remote-access mapping. | [optional] 
**public_port** | **int** | Public port of the server&#39;s remote-access mapping. | [optional] 
**private_address** | **str** | Private address used by the server&#39;s remote-access mapping. | [optional] 
**private_port** | **int** | Private port of the server&#39;s remote-access mapping. | [optional] 
**subscription_active** | **bool** | Whether PMS reports an active subscription for its linked account. | [optional] 
**subscription_state** | **str** | Subscription status reported by PMS for its linked account. | [optional] 
**subscription_features** | **str** | Subscription feature string reported by PMS; not a JSON array. | [optional] 
**error** | [**List[MyPlexError]**](MyPlexError.md) |  | [optional] 

## Example

```python
from openplexapi.models.my_plex_status import MyPlexStatus

# TODO update the JSON string below
json = "{}"
# create an instance of MyPlexStatus from a JSON string
my_plex_status_instance = MyPlexStatus.from_json(json)
# print the JSON string representation of the object
print(MyPlexStatus.to_json())

# convert the object into a dict
my_plex_status_dict = my_plex_status_instance.to_dict()
# create an instance of MyPlexStatus from a dict
my_plex_status_from_dict = MyPlexStatus.from_dict(my_plex_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


