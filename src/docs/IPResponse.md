# IPResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ip** | **str** | The public IP address | [optional] 

## Example

```python
from openplexapi.models.ip_response import IPResponse

# TODO update the JSON string below
json = "{}"
# create an instance of IPResponse from a JSON string
ip_response_instance = IPResponse.from_json(json)
# print the JSON string representation of the object
print(IPResponse.to_json())

# convert the object into a dict
ip_response_dict = ip_response_instance.to_dict()
# create an instance of IPResponse from a dict
ip_response_from_dict = IPResponse.from_dict(ip_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


