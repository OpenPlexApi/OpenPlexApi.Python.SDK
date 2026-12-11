# TranscodeJob


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | [**TranscodeJobType**](TranscodeJobType.md) |  | [optional] 
**generator_id** | **int** |  | [optional] 
**key** | **str** |  | [optional] 
**progress** | **float** |  | [optional] 
**rating_key** | **str** |  | [optional] 
**remaining** | **int** | The number of seconds remaining in this job | [optional] 
**size** | **int** | The size of the result so far | [optional] 
**speed** | **float** | The speed of the transcode; 1.0 means real-time | [optional] 
**target_tag_id** | **int** | The tag associated with the job.  This could be the tag containing the optimizer settings. | [optional] 
**thumb** | **str** |  | [optional] 

## Example

```python
from openplexapi.models.transcode_job import TranscodeJob

# TODO update the JSON string below
json = "{}"
# create an instance of TranscodeJob from a JSON string
transcode_job_instance = TranscodeJob.from_json(json)
# print the JSON string representation of the object
print(TranscodeJob.to_json())

# convert the object into a dict
transcode_job_dict = transcode_job_instance.to_dict()
# create an instance of TranscodeJob from a dict
transcode_job_from_dict = TranscodeJob.from_dict(transcode_job_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


