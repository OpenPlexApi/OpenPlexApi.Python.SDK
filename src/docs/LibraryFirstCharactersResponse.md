# LibraryFirstCharactersResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**LibraryFirstCharactersResponseMediaContainer**](LibraryFirstCharactersResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.library_first_characters_response import LibraryFirstCharactersResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LibraryFirstCharactersResponse from a JSON string
library_first_characters_response_instance = LibraryFirstCharactersResponse.from_json(json)
# print the JSON string representation of the object
print(LibraryFirstCharactersResponse.to_json())

# convert the object into a dict
library_first_characters_response_dict = library_first_characters_response_instance.to_dict()
# create an instance of LibraryFirstCharactersResponse from a dict
library_first_characters_response_from_dict = LibraryFirstCharactersResponse.from_dict(library_first_characters_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


