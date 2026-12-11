# UltraBlurColors


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bottom_left** | **str** | The color (hex) for the bottom left quadrant. | [optional] 
**bottom_right** | **str** | The color (hex) for the bottom right quadrant. | [optional] 
**top_left** | **str** | The color (hex) for the top left quadrant. | [optional] 
**top_right** | **str** | The color (hex) for the top right quadrant. | [optional] 

## Example

```python
from openplexapi.models.ultra_blur_colors import UltraBlurColors

# TODO update the JSON string below
json = "{}"
# create an instance of UltraBlurColors from a JSON string
ultra_blur_colors_instance = UltraBlurColors.from_json(json)
# print the JSON string representation of the object
print(UltraBlurColors.to_json())

# convert the object into a dict
ultra_blur_colors_dict = ultra_blur_colors_instance.to_dict()
# create an instance of UltraBlurColors from a dict
ultra_blur_colors_from_dict = UltraBlurColors.from_dict(ultra_blur_colors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


