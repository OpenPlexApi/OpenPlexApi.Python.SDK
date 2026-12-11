# ArtworkEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of the metadata item. | [optional] 
**type** | [**ArtworkType**](ArtworkType.md) |  | [optional] 
**key** | **str** | The path to the artwork. | [optional] 

## Example

```python
from openplexapi.models.artwork_entry import ArtworkEntry

# TODO update the JSON string below
json = "{}"
# create an instance of ArtworkEntry from a JSON string
artwork_entry_instance = ArtworkEntry.from_json(json)
# print the JSON string representation of the object
print(ArtworkEntry.to_json())

# convert the object into a dict
artwork_entry_dict = artwork_entry_instance.to_dict()
# create an instance of ArtworkEntry from a dict
artwork_entry_from_dict = ArtworkEntry.from_dict(artwork_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


