# SubscriptionsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**media_subscription** | [**List[MediaSubscription]**](MediaSubscription.md) |  | [optional] 

## Example

```python
from openplexapi.models.subscriptions_response_media_container import SubscriptionsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of SubscriptionsResponseMediaContainer from a JSON string
subscriptions_response_media_container_instance = SubscriptionsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(SubscriptionsResponseMediaContainer.to_json())

# convert the object into a dict
subscriptions_response_media_container_dict = subscriptions_response_media_container_instance.to_dict()
# create an instance of SubscriptionsResponseMediaContainer from a dict
subscriptions_response_media_container_from_dict = SubscriptionsResponseMediaContainer.from_dict(subscriptions_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


