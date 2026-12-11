# IdentityResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**claimed** | **bool** | Indicates whether this server has been claimed by a user | [optional] 
**machine_identifier** | **str** | A unique identifier of the computer | [optional] 
**size** | **int** |  | [optional] 
**version** | **str** | The full version string of the PMS | [optional] 

## Example

```python
from openplexapi.models.identity_response_media_container import IdentityResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of IdentityResponseMediaContainer from a JSON string
identity_response_media_container_instance = IdentityResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(IdentityResponseMediaContainer.to_json())

# convert the object into a dict
identity_response_media_container_dict = identity_response_media_container_instance.to_dict()
# create an instance of IdentityResponseMediaContainer from a dict
identity_response_media_container_from_dict = IdentityResponseMediaContainer.from_dict(identity_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


