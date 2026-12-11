# SessionRating

External-source rating in an active session, distinct from a tag.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**image** | **str** | The image identifier associated with an external rating. | [optional] 
**type** | **str** | The source or kind of the external rating. | [optional] 
**value** | [**SessionRatingValue**](SessionRatingValue.md) |  | [optional] 

## Example

```python
from openplexapi.models.session_rating import SessionRating

# TODO update the JSON string below
json = "{}"
# create an instance of SessionRating from a JSON string
session_rating_instance = SessionRating.from_json(json)
# print the JSON string representation of the object
print(SessionRating.to_json())

# convert the object into a dict
session_rating_dict = session_rating_instance.to_dict()
# create an instance of SessionRating from a dict
session_rating_from_dict = SessionRating.from_dict(session_rating_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


