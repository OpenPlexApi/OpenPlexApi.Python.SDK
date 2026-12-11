# openplexapi.RateApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**set_rating**](RateApi.md#set_rating) | **PUT** /:/rate | Rate an item


# **set_rating**
> set_rating(x_plex_client_identifier, identifier, key, rating, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, rated_at=rated_at)

Rate an item

Set the rating on an item.
This API does respond to the GET verb but applications should use PUT

### Example

* Api Key Authentication (token):

```python
import openplexapi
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
    api_instance = openplexapi.RateApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    identifier = 'identifier_example' # str | The identifier of the media provider containing the media to rate.  Typically `com.plexapp.plugins.library`
    key = 'key_example' # str | The key of the item to rate.  This is the `ratingKey` found in metadata items
    rating = openplexapi.SetRatingRatingParameter() # SetRatingRatingParameter | Rating from 0 to 10, or -1 to clear the user rating. The reset sentinel is emitted by RatingMixin.rate and checked by edit_rating in [Python PlexAPI at 2423fbfff7cb293b58dc2007806dfdeb3233e2bd](https://github.com/pkkid/python-plexapi/blob/2423fbfff7cb293b58dc2007806dfdeb3233e2bd/plexapi/mixins/rating.py).
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    rated_at = 56 # int | The time when the rating occurred.  If not present, interpreted as now. (optional)

    try:
        # Rate an item
        api_instance.set_rating(x_plex_client_identifier, identifier, key, rating, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, rated_at=rated_at)
    except Exception as e:
        print("Exception when calling RateApi->set_rating: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **identifier** | **str**| The identifier of the media provider containing the media to rate.  Typically &#x60;com.plexapp.plugins.library&#x60; | 
 **key** | **str**| The key of the item to rate.  This is the &#x60;ratingKey&#x60; found in metadata items | 
 **rating** | [**SetRatingRatingParameter**](.md)| Rating from 0 to 10, or -1 to clear the user rating. The reset sentinel is emitted by RatingMixin.rate and checked by edit_rating in [Python PlexAPI at 2423fbfff7cb293b58dc2007806dfdeb3233e2bd](https://github.com/pkkid/python-plexapi/blob/2423fbfff7cb293b58dc2007806dfdeb3233e2bd/plexapi/mixins/rating.py). | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **rated_at** | **int**| The time when the rating occurred.  If not present, interpreted as now. | [optional] 

### Return type

void (empty response body)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request.  Can occur when parameters are of the wrong type, missing, or if the &#x60;ratedAt&#x60; is in the future |  -  |
**404** | Indicates that no library with the provide identifier can be found or no item can be found with the rating key |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

