# SectionLeavesResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**directory** | [**List[SectionLeafMetadata]**](SectionLeafMetadata.md) |  | [optional] 
**metadata** | [**List[SectionLeafMetadata]**](SectionLeafMetadata.md) |  | [optional] 
**photo** | [**List[SectionLeafMetadata]**](SectionLeafMetadata.md) |  | [optional] 
**video** | [**List[SectionLeafMetadata]**](SectionLeafMetadata.md) |  | [optional] 

## Example

```python
from openplexapi.models.section_leaves_response_media_container import SectionLeavesResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of SectionLeavesResponseMediaContainer from a JSON string
section_leaves_response_media_container_instance = SectionLeavesResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(SectionLeavesResponseMediaContainer.to_json())

# convert the object into a dict
section_leaves_response_media_container_dict = section_leaves_response_media_container_instance.to_dict()
# create an instance of SectionLeavesResponseMediaContainer from a dict
section_leaves_response_media_container_from_dict = SectionLeavesResponseMediaContainer.from_dict(section_leaves_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


