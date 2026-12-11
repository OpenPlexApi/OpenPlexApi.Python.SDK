# GridSize

Number of grid metadata records. Recorded JSON supplies an integer; the official API1.2.5 JSON example also shows a string.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.grid_size import GridSize

# TODO update the JSON string below
json = "{}"
# create an instance of GridSize from a JSON string
grid_size_instance = GridSize.from_json(json)
# print the JSON string representation of the object
print(GridSize.to_json())

# convert the object into a dict
grid_size_dict = grid_size_instance.to_dict()
# create an instance of GridSize from a dict
grid_size_from_dict = GridSize.from_dict(grid_size_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


