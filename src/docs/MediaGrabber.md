# MediaGrabber


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**identifier** | **str** |  | [optional] 
**protocol** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.media_grabber import MediaGrabber

# TODO update the JSON string below
json = "{}"
# create an instance of MediaGrabber from a JSON string
media_grabber_instance = MediaGrabber.from_json(json)
# print the JSON string representation of the object
print(MediaGrabber.to_json())

# convert the object into a dict
media_grabber_dict = media_grabber_instance.to_dict()
# create an instance of MediaGrabber from a dict
media_grabber_from_dict = MediaGrabber.from_dict(media_grabber_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


