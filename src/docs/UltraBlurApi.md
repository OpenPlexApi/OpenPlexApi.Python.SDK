# openplexapi.UltraBlurApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_colors**](UltraBlurApi.md#get_colors) | **GET** /services/ultrablur/colors | Get UltraBlur Colors
[**get_image**](UltraBlurApi.md#get_image) | **GET** /services/ultrablur/image | Get UltraBlur Image


# **get_colors**
> UltraBlurColorsResponse get_colors(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, url=url)

Get UltraBlur Colors

Retrieves the four colors extracted from an image for clients to use to generate an ultrablur image.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.ultra_blur_colors_response import UltraBlurColorsResponse
from openplexapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
# See configuration.py for a list of all supported configuration parameters.
configuration = openplexapi.Configuration(
    host = "https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: token
configuration.api_key['token'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['token'] = 'Bearer'

# Enter a context with an instance of the API client
with openplexapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openplexapi.UltraBlurApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    url = '/library/metadata/217745/art/1718931408' # str | Url for image which requires color extraction. Can be relative PMS library path or absolute url. (optional)

    try:
        # Get UltraBlur Colors
        api_response = api_instance.get_colors(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, url=url)
        print("The response of UltraBlurApi->get_colors:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UltraBlurApi->get_colors: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **url** | **str**| Url for image which requires color extraction. Can be relative PMS library path or absolute url. | [optional] 

### Return type

[**UltraBlurColorsResponse**](UltraBlurColorsResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | The URL is malformed or has a scheme other than HTTP or HTTPS (PMS API 1.2.5). |  -  |
**404** | The image url could not be found. |  -  |
**500** | The server was unable to successfully extract the UltraBlur colors. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_image**
> bytes get_image(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, top_left=top_left, top_right=top_right, bottom_right=bottom_right, bottom_left=bottom_left, width=width, height=height, noise=noise)

Get UltraBlur Image

Retrieves a server-side generated UltraBlur image based on the provided color inputs. Clients should always call this via the photo transcoder endpoint.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
from openplexapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400
# See configuration.py for a list of all supported configuration parameters.
configuration = openplexapi.Configuration(
    host = "https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: token
configuration.api_key['token'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['token'] = 'Bearer'

# Enter a context with an instance of the API client
with openplexapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = openplexapi.UltraBlurApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    top_left = '3f280a' # str | The base color (hex) for the top left quadrant. (optional)
    top_right = '6b4713' # str | The base color (hex) for the top right quadrant. (optional)
    bottom_right = '0f2a43' # str | The base color (hex) for the bottom right quadrant. (optional)
    bottom_left = '1c425d' # str | The base color (hex) for the bottom left quadrant. (optional)
    width = 1920 # int | Width in pixels for the image. (optional)
    height = 1080 # int | Height in pixels for the image. (optional)
    noise = 0 # BoolInt | Whether to add noise to the ouput image. Noise can reduce color banding with the gradients. Image sizes with noise will be larger. (optional) (default to 0)

    try:
        # Get UltraBlur Image
        api_response = api_instance.get_image(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, top_left=top_left, top_right=top_right, bottom_right=bottom_right, bottom_left=bottom_left, width=width, height=height, noise=noise)
        print("The response of UltraBlurApi->get_image:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UltraBlurApi->get_image: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **top_left** | **str**| The base color (hex) for the top left quadrant. | [optional] 
 **top_right** | **str**| The base color (hex) for the top right quadrant. | [optional] 
 **bottom_right** | **str**| The base color (hex) for the bottom right quadrant. | [optional] 
 **bottom_left** | **str**| The base color (hex) for the bottom left quadrant. | [optional] 
 **width** | **int**| Width in pixels for the image. | [optional] 
 **height** | **int**| Height in pixels for the image. | [optional] 
 **noise** | [**BoolInt**](.md)| Whether to add noise to the ouput image. Noise can reduce color banding with the gradients. Image sizes with noise will be larger. | [optional] [default to 0]

### Return type

**bytes**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: image/png, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Requested width and height parameters are out of bounds (maximum 3840 x 2160) |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

