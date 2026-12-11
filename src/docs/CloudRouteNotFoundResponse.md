# CloudRouteNotFoundResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**error** | **str** |  | [optional] 
**status** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.cloud_route_not_found_response import CloudRouteNotFoundResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CloudRouteNotFoundResponse from a JSON string
cloud_route_not_found_response_instance = CloudRouteNotFoundResponse.from_json(json)
# print the JSON string representation of the object
print(CloudRouteNotFoundResponse.to_json())

# convert the object into a dict
cloud_route_not_found_response_dict = cloud_route_not_found_response_instance.to_dict()
# create an instance of CloudRouteNotFoundResponse from a dict
cloud_route_not_found_response_from_dict = CloudRouteNotFoundResponse.from_dict(cloud_route_not_found_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


