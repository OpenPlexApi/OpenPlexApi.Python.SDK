# ResourceStatisticsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**statistics_resources** | [**List[ResourceSample]**](ResourceSample.md) |  | [optional] 

## Example

```python
from openplexapi.models.resource_statistics_response_media_container import ResourceStatisticsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of ResourceStatisticsResponseMediaContainer from a JSON string
resource_statistics_response_media_container_instance = ResourceStatisticsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(ResourceStatisticsResponseMediaContainer.to_json())

# convert the object into a dict
resource_statistics_response_media_container_dict = resource_statistics_response_media_container_instance.to_dict()
# create an instance of ResourceStatisticsResponseMediaContainer from a dict
resource_statistics_response_media_container_from_dict = ResourceStatisticsResponseMediaContainer.from_dict(resource_statistics_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


