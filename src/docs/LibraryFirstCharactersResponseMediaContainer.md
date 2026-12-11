# LibraryFirstCharactersResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**directory** | [**List[LibraryFirstCharactersResponseMediaContainerAllOfDirectoryInner]**](LibraryFirstCharactersResponseMediaContainerAllOfDirectoryInner.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_first_characters_response_media_container import LibraryFirstCharactersResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryFirstCharactersResponseMediaContainer from a JSON string
library_first_characters_response_media_container_instance = LibraryFirstCharactersResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(LibraryFirstCharactersResponseMediaContainer.to_json())

# convert the object into a dict
library_first_characters_response_media_container_dict = library_first_characters_response_media_container_instance.to_dict()
# create an instance of LibraryFirstCharactersResponseMediaContainer from a dict
library_first_characters_response_media_container_from_dict = LibraryFirstCharactersResponseMediaContainer.from_dict(library_first_characters_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


