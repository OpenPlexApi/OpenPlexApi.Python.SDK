# Image

Images such as movie posters and background artwork are represented by Image elements.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Purpose and intended presentation of the image. Known roles include background, backgroundSquare, banner, clearLogo, clearLogoWide, coverArt, coverPoster, coverSquare, and snapshot. Other roles may be returned. | [optional] 
**alt** | **str** | Title to use for accessibility. | [optional] 
**url** | **str** | The relative path or absolute url for the image. | [optional] 

## Example

```python
from openplexapi.models.image import Image

# TODO update the JSON string below
json = "{}"
# create an instance of Image from a JSON string
image_instance = Image.from_json(json)
# print the JSON string representation of the object
print(Image.to_json())

# convert the object into a dict
image_dict = image_instance.to_dict()
# create an instance of Image from a dict
image_from_dict = Image.from_dict(image_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


