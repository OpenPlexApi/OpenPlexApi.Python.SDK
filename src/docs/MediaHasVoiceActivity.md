# MediaHasVoiceActivity

Voice activity detection availability flag returned by PMS. PMS may return this as a boolean or as string values (`\"0\"` or `\"1\"`).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------

## Example

```python
from openplexapi.models.media_has_voice_activity import MediaHasVoiceActivity

# TODO update the JSON string below
json = "{}"
# create an instance of MediaHasVoiceActivity from a JSON string
media_has_voice_activity_instance = MediaHasVoiceActivity.from_json(json)
# print the JSON string representation of the object
print(MediaHasVoiceActivity.to_json())

# convert the object into a dict
media_has_voice_activity_dict = media_has_voice_activity_instance.to_dict()
# create an instance of MediaHasVoiceActivity from a dict
media_has_voice_activity_from_dict = MediaHasVoiceActivity.from_dict(media_has_voice_activity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


