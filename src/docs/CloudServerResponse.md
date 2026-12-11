# CloudServerResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**port** | **int** |  | [optional] 
**scheme** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.cloud_server_response import CloudServerResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CloudServerResponse from a JSON string
cloud_server_response_instance = CloudServerResponse.from_json(json)
# print the JSON string representation of the object
print(CloudServerResponse.to_json())

# convert the object into a dict
cloud_server_response_dict = cloud_server_response_instance.to_dict()
# create an instance of CloudServerResponse from a dict
cloud_server_response_from_dict = CloudServerResponse.from_dict(cloud_server_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


