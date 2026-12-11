# CloudFeature


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Plex cloud feature identifier. | [optional] 
**uuid** | **UUID** | UUID of the Plex cloud feature. | [optional] 

## Example

```python
from openplexapi.models.cloud_feature import CloudFeature

# TODO update the JSON string below
json = "{}"
# create an instance of CloudFeature from a JSON string
cloud_feature_instance = CloudFeature.from_json(json)
# print the JSON string representation of the object
print(CloudFeature.to_json())

# convert the object into a dict
cloud_feature_dict = cloud_feature_instance.to_dict()
# create an instance of CloudFeature from a dict
cloud_feature_from_dict = CloudFeature.from_dict(cloud_feature_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


