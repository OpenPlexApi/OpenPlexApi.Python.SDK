# EPGLanguagesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**EPGLanguagesResponseMediaContainer**](EPGLanguagesResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.epg_languages_response import EPGLanguagesResponse

# TODO update the JSON string below
json = "{}"
# create an instance of EPGLanguagesResponse from a JSON string
epg_languages_response_instance = EPGLanguagesResponse.from_json(json)
# print the JSON string representation of the object
print(EPGLanguagesResponse.to_json())

# convert the object into a dict
epg_languages_response_dict = epg_languages_response_instance.to_dict()
# create an instance of EPGLanguagesResponse from a dict
epg_languages_response_from_dict = EPGLanguagesResponse.from_dict(epg_languages_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


