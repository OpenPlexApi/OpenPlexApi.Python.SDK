# SourceConnectionInformationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**SourceConnectionInformationResponseMediaContainer**](SourceConnectionInformationResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.source_connection_information_response import SourceConnectionInformationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SourceConnectionInformationResponse from a JSON string
source_connection_information_response_instance = SourceConnectionInformationResponse.from_json(json)
# print the JSON string representation of the object
print(SourceConnectionInformationResponse.to_json())

# convert the object into a dict
source_connection_information_response_dict = source_connection_information_response_instance.to_dict()
# create an instance of SourceConnectionInformationResponse from a dict
source_connection_information_response_from_dict = SourceConnectionInformationResponse.from_dict(source_connection_information_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


