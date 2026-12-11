# MetaItemSkipChildren

When found on a show item, indicates that the children (seasons) should be skipped in favor of the grandchildren (episodes). Useful for mini-series, etc.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.meta_item_skip_children import MetaItemSkipChildren

# TODO update the JSON string below
json = "{}"
# create an instance of MetaItemSkipChildren from a JSON string
meta_item_skip_children_instance = MetaItemSkipChildren.from_json(json)
# print the JSON string representation of the object
print(MetaItemSkipChildren.to_json())

# convert the object into a dict
meta_item_skip_children_dict = meta_item_skip_children_instance.to_dict()
# create an instance of MetaItemSkipChildren from a dict
meta_item_skip_children_from_dict = MetaItemSkipChildren.from_dict(meta_item_skip_children_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


