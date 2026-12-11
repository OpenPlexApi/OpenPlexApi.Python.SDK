# Hub


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | A title for this grouping of content | [optional] 
**type** | **str** | The type of the items contained in this hub, or possibly &#x60;mixed&#x60; if there are multiple types | [optional] 
**context** | **str** |  | [optional] 
**hub_identifier** | **str** | A unique identifier for the hub | [optional] 
**hub_key** | **str** | A key at which the exact content currently displayed can be fetched again. This is particularly important when a hub is marked as random and requesting the &#x60;key&#x60; may get different results. It&#39;s otherwise optional. | [optional] 
**key** | **str** | The key at which all of the content for this hub can be retrieved | [optional] 
**metadata** | [**List[Metadata]**](Metadata.md) |  | [optional] 
**more** | **bool** | \&quot;A boolean indicating that the hub contains more than what&#39;s included in the current response.\&quot; | [optional] 
**promoted** | **bool** | Indicating if the hub should be promoted to the user&#39;s homescreen | [optional] 
**random** | **bool** | Indicating that the contents of the hub may change on each request | [optional] 
**reason** | **str** | Reason for hub inclusion (e.g. \&quot;because you watched\&quot;). | [optional] 
**reason_id** | **int** | ID of the item that triggered the reason. | [optional] 
**reason_title** | **str** | Human-readable reason title. | [optional] 
**size** | **int** |  | [optional] 
**style** | **str** | A suggestion on how this hub&#39;s contents might be displayed by a client. Some examples include &#x60;hero&#x60;, &#x60;list&#x60;, &#x60;spotlight&#x60;, and &#x60;upsell&#x60; | [optional] 
**subtype** | **str** | The subtype of the items contained in this hub, or possibly &#x60;mixed&#x60; if there are multiple types | [optional] 
**total_size** | **int** |  | [optional] 

## Example

```python
from openplexapi.models.hub import Hub

# TODO update the JSON string below
json = "{}"
# create an instance of Hub from a JSON string
hub_instance = Hub.from_json(json)
# print the JSON string representation of the object
print(Hub.to_json())

# convert the object into a dict
hub_dict = hub_instance.to_dict()
# create an instance of Hub from a dict
hub_from_dict = Hub.from_dict(hub_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


