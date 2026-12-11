# MetaItemUseOriginalTitle

Whether to display the original title. Plex may return a boolean or the string '0' (false) or '1' (true).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.meta_item_use_original_title import MetaItemUseOriginalTitle

# TODO update the JSON string below
json = "{}"
# create an instance of MetaItemUseOriginalTitle from a JSON string
meta_item_use_original_title_instance = MetaItemUseOriginalTitle.from_json(json)
# print the JSON string representation of the object
print(MetaItemUseOriginalTitle.to_json())

# convert the object into a dict
meta_item_use_original_title_dict = meta_item_use_original_title_instance.to_dict()
# create an instance of MetaItemUseOriginalTitle from a dict
meta_item_use_original_title_from_dict = MetaItemUseOriginalTitle.from_dict(meta_item_use_original_title_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


