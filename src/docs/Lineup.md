# Lineup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**type** | **str** | The type of this object (&#x60;lineup&#x60; in this case) | [optional] 
**identifier** | **str** | Lineup identifier. | [optional] 
**key** | **str** | API key for this lineup. | [optional] 
**lineup_type** | [**ServerLineupLineupType**](ServerLineupLineupType.md) |  | [optional] 
**location** | **str** |  | [optional] 
**uuid** | **str** | The uuid of this lineup | [optional] 

## Example

```python
from openplexapi.models.lineup import Lineup

# TODO update the JSON string below
json = "{}"
# create an instance of Lineup from a JSON string
lineup_instance = Lineup.from_json(json)
# print the JSON string representation of the object
print(Lineup.to_json())

# convert the object into a dict
lineup_dict = lineup_instance.to_dict()
# create an instance of Lineup from a dict
lineup_from_dict = Lineup.from_dict(lineup_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


