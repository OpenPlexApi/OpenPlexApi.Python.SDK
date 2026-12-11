# UpdaterStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**UpdaterStatusResponseMediaContainer**](UpdaterStatusResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.updater_status_response import UpdaterStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of UpdaterStatusResponse from a JSON string
updater_status_response_instance = UpdaterStatusResponse.from_json(json)
# print the JSON string representation of the object
print(UpdaterStatusResponse.to_json())

# convert the object into a dict
updater_status_response_dict = updater_status_response_instance.to_dict()
# create an instance of UpdaterStatusResponse from a dict
updater_status_response_from_dict = UpdaterStatusResponse.from_dict(updater_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


