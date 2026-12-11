# ProgressResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**size** | **int** |  | [optional] 
**video** | [**List[Metadata]**](Metadata.md) |  | [optional] 

## Example

```python
from openplexapi.models.progress_response_media_container import ProgressResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of ProgressResponseMediaContainer from a JSON string
progress_response_media_container_instance = ProgressResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(ProgressResponseMediaContainer.to_json())

# convert the object into a dict
progress_response_media_container_dict = progress_response_media_container_instance.to_dict()
# create an instance of ProgressResponseMediaContainer from a dict
progress_response_media_container_from_dict = ProgressResponseMediaContainer.from_dict(progress_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


