# MediaQuery

Plex media-query keys serialized as top-level query parameters using form style with explode. Named fields below cover common selectors; dynamic media fields and operator-suffixed keys such as title=, rating, push, or and pop are also supported by the PMS API 1.2.5 media-query language. This is not a literal mediaQuery string parameter.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**MediaType**](MediaType.md) | The type of media to retrieve or filter by. | [optional] 
**group** | **str** | Field to group results by (similar to SQL GROUP BY) | [optional] 
**limit** | **int** | Maximum number of results to return | [optional] 
**sort** | **str** | Field(s) to sort by, with optional modifiers. Use comma to separate multiple fields, and :desc or :nullsLast for modifiers (e.g., \&quot;duration:desc,index\&quot;) | [optional] 
**source_type** | **int** | Change the default level to which fields refer (used with type for hierarchical queries) | [optional] 

## Example

```python
from openplexapi.models.media_query import MediaQuery

# TODO update the JSON string below
json = "{}"
# create an instance of MediaQuery from a JSON string
media_query_instance = MediaQuery.from_json(json)
# print the JSON string representation of the object
print(MediaQuery.to_json())

# convert the object into a dict
media_query_dict = media_query_instance.to_dict()
# create an instance of MediaQuery from a dict
media_query_from_dict = MediaQuery.from_dict(media_query_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


