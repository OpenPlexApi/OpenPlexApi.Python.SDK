# Release


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**added** | **str** | A list of what has been added in this version | [optional] 
**download_url** | **str** | The URL of where this update is available | [optional] 
**fixed** | **str** | A list of what has been fixed in this version | [optional] 
**key** | **str** | The URL key of the update | [optional] 
**state** | [**ReleaseState**](ReleaseState.md) | The status of this update.  - available - This release is available - downloading - This release is downloading - downloaded - This release has been downloaded - installing - This release is installing - tonight - This release will be installed tonight - skipped - This release has been skipped - error - This release has an error - notify - This release is only notifying it is available (typically because it cannot be installed on this setup) - done - This release is complete | [optional] 
**version** | **str** | The version available | [optional] 

## Example

```python
from openplexapi.models.release import Release

# TODO update the JSON string below
json = "{}"
# create an instance of Release from a JSON string
release_instance = Release.from_json(json)
# print the JSON string representation of the object
print(Release.to_json())

# convert the object into a dict
release_dict = release_instance.to_dict()
# create an instance of Release from a dict
release_from_dict = Release.from_dict(release_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


