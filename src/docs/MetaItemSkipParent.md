# MetaItemSkipParent

When present on an episode or track item, indicates parent should be skipped in favor of grandparent (show).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.meta_item_skip_parent import MetaItemSkipParent

# TODO update the JSON string below
json = "{}"
# create an instance of MetaItemSkipParent from a JSON string
meta_item_skip_parent_instance = MetaItemSkipParent.from_json(json)
# print the JSON string representation of the object
print(MetaItemSkipParent.to_json())

# convert the object into a dict
meta_item_skip_parent_dict = meta_item_skip_parent_instance.to_dict()
# create an instance of MetaItemSkipParent from a dict
meta_item_skip_parent_from_dict = MetaItemSkipParent.from_dict(meta_item_skip_parent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


