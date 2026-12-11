# StreamLoudness

Integrated loudness in LUFS. Plex may return a numeric value as a number or numeric string, or the sentinel string \"-inf\".

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.stream_loudness import StreamLoudness

# TODO update the JSON string below
json = "{}"
# create an instance of StreamLoudness from a JSON string
stream_loudness_instance = StreamLoudness.from_json(json)
# print the JSON string representation of the object
print(StreamLoudness.to_json())

# convert the object into a dict
stream_loudness_dict = stream_loudness_instance.to_dict()
# create an instance of StreamLoudness from a dict
stream_loudness_from_dict = StreamLoudness.from_dict(stream_loudness_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


