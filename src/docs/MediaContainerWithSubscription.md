# MediaContainerWithSubscription


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SubscriptionsResponseMediaContainer**](SubscriptionsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.media_container_with_subscription import MediaContainerWithSubscription

# TODO update the JSON string below
json = "{}"
# create an instance of MediaContainerWithSubscription from a JSON string
media_container_with_subscription_instance = MediaContainerWithSubscription.from_json(json)
# print the JSON string representation of the object
print(MediaContainerWithSubscription.to_json())

# convert the object into a dict
media_container_with_subscription_dict = media_container_with_subscription_instance.to_dict()
# create an instance of MediaContainerWithSubscription from a dict
media_container_with_subscription_from_dict = MediaContainerWithSubscription.from_dict(media_container_with_subscription_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


