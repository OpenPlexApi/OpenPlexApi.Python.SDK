# UltraBlurColorsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**media_container** | [**UltraBlurColorsResponseMediaContainer**](UltraBlurColorsResponseMediaContainer.md) |  | [optional] 

## Example

```python
from openplexapi.models.ultra_blur_colors_response import UltraBlurColorsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of UltraBlurColorsResponse from a JSON string
ultra_blur_colors_response_instance = UltraBlurColorsResponse.from_json(json)
# print the JSON string representation of the object
print(UltraBlurColorsResponse.to_json())

# convert the object into a dict
ultra_blur_colors_response_dict = ultra_blur_colors_response_instance.to_dict()
# create an instance of UltraBlurColorsResponse from a dict
ultra_blur_colors_response_from_dict = UltraBlurColorsResponse.from_dict(ultra_blur_colors_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


