# Collection

A collection of related media items.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**art_blur_hash** | **str** | Blur hash for collection art. | [optional] 
**collection_filter_based_on_user** | **bool** | Whether the smart collection filter is based on the current user. | [optional] 
**collection_mode** | [**CollectionMode**](CollectionMode.md) |  | [optional] 
**collection_published** | **bool** | Whether the collection is published to Plex Discover. | [optional] 
**collection_sort** | **str** | Sort order for items in the collection. | [optional] 
**last_rated_at** | **int** | Timestamp of the last user rating. | [optional] 
**thumb_blur_hash** | **str** | Blur hash for collection thumbnail. | [optional] 
**user_rating** | **float** | User star rating (0-10). | [optional] 

## Example

```python
from openplexapi.models.collection import Collection

# TODO update the JSON string below
json = "{}"
# create an instance of Collection from a JSON string
collection_instance = Collection.from_json(json)
# print the JSON string representation of the object
print(Collection.to_json())

# convert the object into a dict
collection_dict = collection_instance.to_dict()
# create an instance of Collection from a dict
collection_from_dict = Collection.from_dict(collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


