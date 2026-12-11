# TopUserAccount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**global_view_count** | **int** |  | [optional] 
**id** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.top_user_account import TopUserAccount

# TODO update the JSON string below
json = "{}"
# create an instance of TopUserAccount from a JSON string
top_user_account_instance = TopUserAccount.from_json(json)
# print the JSON string representation of the object
print(TopUserAccount.to_json())

# convert the object into a dict
top_user_account_dict = top_user_account_instance.to_dict()
# create an instance of TopUserAccount from a dict
top_user_account_from_dict = TopUserAccount.from_dict(top_user_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


