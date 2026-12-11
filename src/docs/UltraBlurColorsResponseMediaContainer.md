# UltraBlurColorsResponseMediaContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**identifier** | **str** |  | [optional] 
**offset** | **int** | Offset of the first returned item. The &#x60;X-Plex-Container-Start&#x60; header may also report this value. | [optional] 
**size** | **int** |  | [optional] 
**total_size** | **int** | Total size of the result set. The &#x60;X-Plex-Container-Total-Size&#x60; header may also report this value. | [optional] 
**ultra_blur_colors** | [**List[UltraBlurColors]**](UltraBlurColors.md) |  | [optional] 

## Example

```python
from openplexapi.models.ultra_blur_colors_response_media_container import UltraBlurColorsResponseMediaContainer

# TODO update the JSON string below
json = "{}"
# create an instance of UltraBlurColorsResponseMediaContainer from a JSON string
ultra_blur_colors_response_media_container_instance = UltraBlurColorsResponseMediaContainer.from_json(json)
# print the JSON string representation of the object
print(UltraBlurColorsResponseMediaContainer.to_json())

# convert the object into a dict
ultra_blur_colors_response_media_container_dict = ultra_blur_colors_response_media_container_instance.to_dict()
# create an instance of UltraBlurColorsResponseMediaContainer from a dict
ultra_blur_colors_response_media_container_from_dict = UltraBlurColorsResponseMediaContainer.from_dict(ultra_blur_colors_response_media_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


