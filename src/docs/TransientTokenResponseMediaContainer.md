# TransientTokenResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**token** | **str** | The transient token | [optional] 

## Example

```python
from openplexapi.models.transient_token_response_media_container import TransientTokenResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of TransientTokenResponseMediaContainer from a JSON string
transient_token_response_media_container_instance = TransientTokenResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(TransientTokenResponseMediaContainer.to_json())

# convert the object into a dict
transient_token_response_media_container_dict = transient_token_response_media_container_instance.to_dict()
# create an instance of TransientTokenResponseMediaContainer from a dict
transient_token_response_media_container_from_dict = TransientTokenResponseMediaContainer.from_dict(transient_token_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


