# MetadataPage

Paging attributes and item arrays inside a metadata response's MediaContainer.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**directory** | [**List[Metadata]**](Metadata.md) | Navigation folders or metadata items returned under the Directory element. | [optional] 
**metadata** | [**List[Metadata]**](Metadata.md) |  | [optional] 
**photo** | [**List[Metadata]**](Metadata.md) | Photo items returned under the Photo element. | [optional] 
**video** | [**List[Metadata]**](Metadata.md) | Video items, including photo-library clips, returned under the Video element. | [optional] 

## Example

```python
from openplexapi.models.metadata_page import MetadataPage

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataPage from a JSON string
metadata_page_instance = MetadataPage.from_json(json)
# print the JSON string representation of the object
print(MetadataPage.to_json())

# convert the object into a dict
metadata_page_dict = metadata_page_instance.to_dict()
# create an instance of MetadataPage from a dict
metadata_page_from_dict = MetadataPage.from_dict(metadata_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


