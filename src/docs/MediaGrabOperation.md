# MediaGrabOperation

A media grab operation represents a scheduled or active recording of media

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current_size** | **int** |  | [optional] 
**grabber_identifier** | **str** |  | [optional] 
**grabber_protocol** | **str** |  | [optional] 
**id** | **str** |  | [optional] 
**key** | **str** |  | [optional] 
**media_index** | **int** |  | [optional] 
**media_subscription_id** | **int** |  | [optional] 
**metadata** | [**Metadata**](Metadata.md) |  | [optional] 
**percent** | **float** |  | [optional] 
**provider** | **str** |  | [optional] 
**status** | [**MediaGrabOperationStatus**](MediaGrabOperationStatus.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_grab_operation import MediaGrabOperation

# TODO update the JSON string below
json = "{}"
# create an instance of MediaGrabOperation from a JSON string
media_grab_operation_instance = MediaGrabOperation.from_json(json)
# print the JSON string representation of the object
print(MediaGrabOperation.to_json())

# convert the object into a dict
media_grab_operation_dict = media_grab_operation_instance.to_dict()
# create an instance of MediaGrabOperation from a dict
media_grab_operation_from_dict = MediaGrabOperation.from_dict(media_grab_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


