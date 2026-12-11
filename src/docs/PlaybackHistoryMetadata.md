# PlaybackHistoryMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of the item played | [optional] 
**type** | **str** | The metadata type of the item played | [optional] 
**account_id** | **int** | The account id of this playback | [optional] 
**device_id** | **int** | The device id which played the item | [optional] 
**grandparent_rating_key** | **str** | The rating key of the grandparent item | [optional] 
**grandparent_title** | **str** | The title of the grandparent item (e.g. show name for an episode) | [optional] 
**history_key** | **str** | The key for this individual history item | [optional] 
**index** | **int** | The index of the item (e.g. episode number) | [optional] 
**key** | **str** | The metadata key for the item played | [optional] 
**library_section_id** | **str** | The library section id containing the item played | [optional] 
**originally_available_at** | **str** | The originally available at of the item played | [optional] 
**parent_index** | **int** | The index of the parent item (e.g. season number) | [optional] 
**parent_title** | **str** | The title of the parent item (e.g. season name for an episode) | [optional] 
**rating_key** | **str** | The rating key for the item played | [optional] 
**thumb** | **str** | The thumb of the item played | [optional] 
**viewed_at** | **int** | The time when the item was played | [optional] 
**parent_key** | **str** | The &#x60;key&#x60; of the parent | [optional] 
**grandparent_key** | **str** | The &#x60;key&#x60; of the grandparent | [optional] 
**parent_thumb** | **str** | The &#x60;thumb&#x60; of the parent | [optional] 
**grandparent_thumb** | **str** | The &#x60;thumb&#x60; of the grandparent | [optional] 
**grandparent_art** | **str** | The &#x60;art&#x60; of the grandparent | [optional] 

## Example

```python
from openplexapi.models.playback_history_metadata import PlaybackHistoryMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of PlaybackHistoryMetadata from a JSON string
playback_history_metadata_instance = PlaybackHistoryMetadata.from_json(json)
# print the JSON string representation of the object
print(PlaybackHistoryMetadata.to_json())

# convert the object into a dict
playback_history_metadata_dict = playback_history_metadata_instance.to_dict()
# create an instance of PlaybackHistoryMetadata from a dict
playback_history_metadata_from_dict = PlaybackHistoryMetadata.from_dict(playback_history_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


