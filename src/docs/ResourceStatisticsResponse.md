# ResourceStatisticsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ResourceStatisticsResponseMediaContainer**](ResourceStatisticsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.resource_statistics_response import ResourceStatisticsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ResourceStatisticsResponse from a JSON string
resource_statistics_response_instance = ResourceStatisticsResponse.from_json(json)
# print the JSON string representation of the object
print(ResourceStatisticsResponse.to_json())

# convert the object into a dict
resource_statistics_response_dict = resource_statistics_response_instance.to_dict()
# create an instance of ResourceStatisticsResponse from a dict
resource_statistics_response_from_dict = ResourceStatisticsResponse.from_dict(resource_statistics_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


