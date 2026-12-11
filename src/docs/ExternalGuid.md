# ExternalGuid


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Provider-qualified external identifier. Known prefixes include imdb://, tmdb:// and tvdb://; the list is not exhaustive. | 

## Example

```python
from openplexapi.models.external_guid import ExternalGuid

# TODO update the JSON string below
json = "{}"
# create an instance of ExternalGuid from a JSON string
external_guid_instance = ExternalGuid.from_json(json)
# print the JSON string representation of the object
print(ExternalGuid.to_json())

# convert the object into a dict
external_guid_dict = external_guid_instance.to_dict()
# create an instance of ExternalGuid from a dict
external_guid_from_dict = ExternalGuid.from_dict(external_guid_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


