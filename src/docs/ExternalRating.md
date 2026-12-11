# ExternalRating

A rating from an external source, distinct from a metadata tag or scalar item rating.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**image** | **str** | The image identifier associated with an external rating. | [optional] 
**type** | **str** | The source or kind of the external rating. | [optional] 
**value** | **float** | The numeric value of the external rating. | [optional] 

## Example

```python
from openplexapi.models.external_rating import ExternalRating

# TODO update the JSON string below
json = "{}"
# create an instance of ExternalRating from a JSON string
external_rating_instance = ExternalRating.from_json(json)
# print the JSON string representation of the object
print(ExternalRating.to_json())

# convert the object into a dict
external_rating_dict = external_rating_instance.to_dict()
# create an instance of ExternalRating from a dict
external_rating_from_dict = ExternalRating.from_dict(external_rating_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


