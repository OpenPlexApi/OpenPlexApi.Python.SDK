# StreamAlbumGain

ReplayGain album gain in dB, encoded as a number or a numeric string.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.stream_album_gain import StreamAlbumGain

# TODO update the JSON string below
json = "{}"
# create an instance of StreamAlbumGain from a JSON string
stream_album_gain_instance = StreamAlbumGain.from_json(json)
# print the JSON string representation of the object
print(StreamAlbumGain.to_json())

# convert the object into a dict
stream_album_gain_dict = stream_album_gain_instance.to_dict()
# create an instance of StreamAlbumGain from a dict
stream_album_gain_from_dict = StreamAlbumGain.from_dict(stream_album_gain_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


