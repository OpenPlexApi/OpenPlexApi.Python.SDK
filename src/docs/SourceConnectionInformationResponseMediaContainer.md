# SourceConnectionInformationResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**device** | [**ConnectionInfo**](ConnectionInfo.md) |  | [optional] 

## Example

```python
from openplexapi.models.source_connection_information_response_media_container import SourceConnectionInformationResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of SourceConnectionInformationResponseMediaContainer from a JSON string
source_connection_information_response_media_container_instance = SourceConnectionInformationResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(SourceConnectionInformationResponseMediaContainer.to_json())

# convert the object into a dict
source_connection_information_response_media_container_dict = source_connection_information_response_media_container_instance.to_dict()
# create an instance of SourceConnectionInformationResponseMediaContainer from a dict
source_connection_information_response_media_container_from_dict = SourceConnectionInformationResponseMediaContainer.from_dict(source_connection_information_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


