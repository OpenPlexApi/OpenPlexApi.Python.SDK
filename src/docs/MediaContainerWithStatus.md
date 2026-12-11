# MediaContainerWithStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**MediaContainerWithStatusMediaContainer**](MediaContainerWithStatusMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_status import MediaContainerWithStatus

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithStatus from a JSON string
media_container_with_status_instance = MediaContainerWithStatus.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithStatus.to_json())

# convert the object into a dict
media_container_with_status_dict = media_container_with_status_instance.to_dict()
# create an instance of MediaContainerWithStatus from a dict
media_container_with_status_from_dict = MediaContainerWithStatus.from_dict(media_container_with_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


