# SessionRatingValue

External rating value in an active session; JSON numeric strings are corroborated by the pinned Tracearr fixture.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.session_rating_value import SessionRatingValue

# TODO update the JSON string below
json = "{}"
# create an instance of SessionRatingValue from a JSON string
session_rating_value_instance = SessionRatingValue.from_json(json)
# print the JSON string representation of the object
print(SessionRatingValue.to_json())

# convert the object into a dict
session_rating_value_dict = session_rating_value_instance.to_dict()
# create an instance of SessionRatingValue from a dict
session_rating_value_from_dict = SessionRatingValue.from_dict(session_rating_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


