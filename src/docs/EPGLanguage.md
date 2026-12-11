# EPGLanguage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**code** | **str** | 3 letter language code | [optional] 

## Example

```python
from openplexapi.models.epg_language import EPGLanguage

# TODO update the JSON string below
json = "{}"
# create an instance of EPGLanguage from a JSON string
epg_language_instance = EPGLanguage.from_json(json)
# print the JSON string representation of the object
print(EPGLanguage.to_json())

# convert the object into a dict
epg_language_dict = epg_language_instance.to_dict()
# create an instance of EPGLanguage from a dict
epg_language_from_dict = EPGLanguage.from_dict(epg_language_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


