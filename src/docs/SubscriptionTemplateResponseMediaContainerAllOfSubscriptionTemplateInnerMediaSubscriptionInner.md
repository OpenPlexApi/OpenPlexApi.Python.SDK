# SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of this subscription type. | [optional] 
**type** | **int** | Metadata type number for the subscription template. | [optional] 
**airings_type** | **str** | Type of airings included by the subscription template. | [optional] 
**created_at** | **int** |  | [optional] 
**directory** | **Dict[str, object]** | Media Matching Hints | [optional] 
**duration_total** | **int** | Only included if &#x60;includeStorage&#x60; is specified | [optional] 
**key** | **str** |  | [optional] 
**library_section_title** | **str** | Title of the library section targeted by the template. | [optional] 
**location_path** | **str** | Recording location path for the subscription template. | [optional] 
**media_grab_operation** | [**List[MediaGrabOperation]**](MediaGrabOperation.md) |  | [optional] 
**playlist** | **Dict[str, object]** | Media Matching Hints | [optional] 
**setting** | [**List[Setting]**](Setting.md) |  | [optional] 
**storage_total** | **int** | Only included if &#x60;includeStorage&#x60; is specified | [optional] 
**target_library_section_id** | **int** | Library section where this subscription will record. | [optional] 
**target_section_location_id** | **int** | The library section location id for where the item is to be recorded | [optional] 
**video** | **Dict[str, object]** | Media Matching Hints | [optional] 
**parameters** | **str** | Parameter string for creating this subscription. | [optional] 
**selected** | **bool** | Whether this subscription template is selected. | [optional] 

## Example

```python
from openplexapi.models.subscription_template_response_media_container_all_of_subscription_template_inner_media_subscription_inner import SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner

# TODO update the JSON string below
json = "{}"
# create an instance of SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner from a JSON string
subscription_template_response_media_container_all_of_subscription_template_inner_media_subscription_inner_instance = SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner.from_json(json)
# print the JSON string representation of the object
print(SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner.to_json())

# convert the object into a dict
subscription_template_response_media_container_all_of_subscription_template_inner_media_subscription_inner_dict = subscription_template_response_media_container_all_of_subscription_template_inner_media_subscription_inner_instance.to_dict()
# create an instance of SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner from a dict
subscription_template_response_media_container_all_of_subscription_template_inner_media_subscription_inner_from_dict = SubscriptionTemplateResponseMediaContainerAllOfSubscriptionTemplateInnerMediaSubscriptionInner.from_dict(subscription_template_response_media_container_all_of_subscription_template_inner_media_subscription_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


