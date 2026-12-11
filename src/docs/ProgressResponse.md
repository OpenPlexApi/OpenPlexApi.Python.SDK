# ProgressResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**ProgressResponseMediaContainer**](ProgressResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.progress_response import ProgressResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ProgressResponse from a JSON string
progress_response_instance = ProgressResponse.from_json(json)
# print the JSON string representation of the object
print(ProgressResponse.to_json())

# convert the object into a dict
progress_response_dict = progress_response_instance.to_dict()
# create an instance of ProgressResponse from a dict
progress_response_from_dict = ProgressResponse.from_dict(progress_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


