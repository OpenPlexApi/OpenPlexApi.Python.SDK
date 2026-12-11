# ConnectionInfoWrapper


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device** | [**ConnectionInfo**](ConnectionInfo.md) |  | [optional] 

## Example

```python
from openplexapi.models.connection_info_wrapper import ConnectionInfoWrapper

# TODO update the JSON string below
json = "{}"
# create an instance of ConnectionInfoWrapper from a JSON string
connection_info_wrapper_instance = ConnectionInfoWrapper.from_json(json)
# print the JSON string representation of the object
print(ConnectionInfoWrapper.to_json())

# convert the object into a dict
connection_info_wrapper_dict = connection_info_wrapper_instance.to_dict()
# create an instance of ConnectionInfoWrapper from a dict
connection_info_wrapper_from_dict = ConnectionInfoWrapper.from_dict(connection_info_wrapper_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


