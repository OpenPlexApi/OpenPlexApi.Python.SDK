# StreamPeak

Track peak amplitude. Plex may return a numeric value as a number or numeric string, or the sentinel string \"-inf\".

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.stream_peak import StreamPeak

# TODO update the JSON string below
json = "{}"
# create an instance of StreamPeak from a JSON string
stream_peak_instance = StreamPeak.from_json(json)
# print the JSON string representation of the object
print(StreamPeak.to_json())

# convert the object into a dict
stream_peak_dict = stream_peak_instance.to_dict()
# create an instance of StreamPeak from a dict
stream_peak_from_dict = StreamPeak.from_dict(stream_peak_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


