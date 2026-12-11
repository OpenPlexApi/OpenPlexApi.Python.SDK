# StatusContainer

Container contents with a status and optional message, as selected by the official PMS API 1.2.5 DVR responses. This schema does not introduce another MediaContainer envelope.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**status** | **int** | A status indicator. If present and non-zero, indicates an error. | [optional] 
**message** | **str** | Message associated with the container status, typically describing an error. | [optional] 

## Example

```python
from openplexapi.models.status_container import StatusContainer

# TODO update the JSON string below
json = "{}"
# create an instance of StatusContainer from a JSON string
status_container_instance = StatusContainer.from_json(json)
# print the JSON string representation of the object
print(StatusContainer.to_json())

# convert the object into a dict
status_container_dict = status_container_instance.to_dict()
# create an instance of StatusContainer from a dict
status_container_from_dict = StatusContainer.from_dict(status_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


