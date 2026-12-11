# StreamGain

Track replay gain in dB, encoded as a number or a numeric string.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.stream_gain import StreamGain

# TODO update the JSON string below
json = "{}"
# create an instance of StreamGain from a JSON string
stream_gain_instance = StreamGain.from_json(json)
# print the JSON string representation of the object
print(StreamGain.to_json())

# convert the object into a dict
stream_gain_dict = stream_gain_instance.to_dict()
# create an instance of StreamGain from a dict
stream_gain_from_dict = StreamGain.from_dict(stream_gain_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


