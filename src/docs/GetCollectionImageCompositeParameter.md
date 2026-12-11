# GetCollectionImageCompositeParameter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **int** | Limit composite to specified metadata types | [optional] 
**format** | **str** | The image type | [optional] 
**background_color** | **str** | 6 character hex RGB value for background color for image | [optional] 
**border** | **int** | The width of the intra-image border | [optional] 
**cols** | **int** | Number of columns to construct in the composite image | [optional] 
**crop** | **str** | Where to crop source images to fit into composite image proportions | [optional] 
**height** | **int** | The height of the image | [optional] 
**media** | **str** | The default image type to use as the sources | [optional] 
**repeat** | **bool** | Allow repetion of images if there are not enough source images to fill grid | [optional] 
**rows** | **int** | Number of rows to construct in the composite image | [optional] 
**width** | **int** | The width of the image | [optional] 

## Example

```python
from openplexapi.models.get_collection_image_composite_parameter import GetCollectionImageCompositeParameter

# TODO update the JSON string below
json = "{}"
# create an instance of GetCollectionImageCompositeParameter from a JSON string
get_collection_image_composite_parameter_instance = GetCollectionImageCompositeParameter.from_json(json)
# print the JSON string representation of the object
print(GetCollectionImageCompositeParameter.to_json())

# convert the object into a dict
get_collection_image_composite_parameter_dict = get_collection_image_composite_parameter_instance.to_dict()
# create an instance of GetCollectionImageCompositeParameter from a dict
get_collection_image_composite_parameter_from_dict = GetCollectionImageCompositeParameter.from_dict(get_collection_image_composite_parameter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


