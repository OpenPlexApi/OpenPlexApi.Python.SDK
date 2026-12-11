# ActivityListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ActivityListResponseMediaContainer**](ActivityListResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.activity_list_response import ActivityListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ActivityListResponse from a JSON string
activity_list_response_instance = ActivityListResponse.from_json(json)
# print the JSON string representation of the object
print(ActivityListResponse.to_json())

# convert the object into a dict
activity_list_response_dict = activity_list_response_instance.to_dict()
# create an instance of ActivityListResponse from a dict
activity_list_response_from_dict = ActivityListResponse.from_dict(activity_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


