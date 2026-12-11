# ManagedHub


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of this hub | [optional] 
**home_visibility** | [**ManagedHubHomeVisibility**](ManagedHubHomeVisibility.md) | Whether this hub is visible on the home screen   - all: Visible to all users   - none: Visible to no users   - admin: Visible to only admin users   - shared: Visible to shared users | [optional] 
**identifier** | **str** | The identifier for this hub | [optional] 
**promoted_to_own_home** | **bool** | Whether this hub is visible to admin user home | [optional] 
**promoted_to_recommended** | **bool** | Whether this hub is promoted to all for recommendations | [optional] 
**promoted_to_shared_home** | **bool** | Whether this hub is visible to shared user&#39;s home | [optional] 
**recommendations_visibility** | [**ManagedHubRecommendationsVisibility**](ManagedHubRecommendationsVisibility.md) | The visibility of this hub in recommendations:   - all: Visible to all users   - none: Visible to no users   - admin: Visible to only admin users   - shared: Visible to shared users | [optional] 

## Example

```python
from openplexapi.models.managed_hub import ManagedHub

# TODO update the JSON string below
json = "{}"
# create an instance of ManagedHub from a JSON string
managed_hub_instance = ManagedHub.from_json(json)
# print the JSON string representation of the object
print(ManagedHub.to_json())

# convert the object into a dict
managed_hub_dict = managed_hub_instance.to_dict()
# create an instance of ManagedHub from a dict
managed_hub_from_dict = ManagedHub.from_dict(managed_hub_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


