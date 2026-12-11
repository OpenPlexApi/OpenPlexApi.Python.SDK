# MediaSubscription

A media subscription contains a representation of metadata desired to be recorded

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | **int** | The metadata type of the root item of the subscription | [optional] 
**airings_type** | [**MediaSubscriptionAiringsType**](MediaSubscriptionAiringsType.md) |  | [optional] 
**created_at** | **int** |  | [optional] 
**directory** | **Dict[str, object]** | Media Matching Hints | [optional] 
**duration_total** | **int** | Only included if &#x60;includeStorage&#x60; is specified | [optional] 
**key** | **str** |  | [optional] 
**library_section_title** | **str** |  | [optional] 
**location_path** | **str** |  | [optional] 
**media_grab_operation** | [**List[MediaGrabOperation]**](MediaGrabOperation.md) |  | [optional] 
**playlist** | **Dict[str, object]** | Media Matching Hints | [optional] 
**setting** | [**List[Setting]**](Setting.md) |  | [optional] 
**storage_total** | **int** | Only included if &#x60;includeStorage&#x60; is specified | [optional] 
**target_library_section_id** | **int** | The library section id for where the item is to be recorded | [optional] 
**target_section_location_id** | **int** | The library section location id for where the item is to be recorded | [optional] 
**video** | **Dict[str, object]** | Media Matching Hints | [optional] 

## Example

```python
from openplexapi.models.media_subscription import MediaSubscription

# TODO update the JSON string below
json = "{}"
# create an instance of MediaSubscription from a JSON string
media_subscription_instance = MediaSubscription.from_json(json)
# print the JSON string representation of the object
print(MediaSubscription.to_json())

# convert the object into a dict
media_subscription_dict = media_subscription_instance.to_dict()
# create an instance of MediaSubscription from a dict
media_subscription_from_dict = MediaSubscription.from_dict(media_subscription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


