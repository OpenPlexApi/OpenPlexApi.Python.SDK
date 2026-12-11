# openplexapi.PlexTvAuthenticationApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_legacy_pin**](PlexTvAuthenticationApi.md#create_legacy_pin) | **POST** /pins.xml | Create Legacy PIN


# **create_legacy_pin**
> str create_legacy_pin()

Create Legacy PIN

Legacy PIN creation (XML).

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
    api_instance = openplexapi.PlexTvAuthenticationApi(api_client)

    try:
        # Create Legacy PIN
        api_response = api_instance.create_legacy_pin()
        print("The response of PlexTvAuthenticationApi->create_legacy_pin:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlexTvAuthenticationApi->create_legacy_pin: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

**str**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/xml, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Legacy PIN created. The XML response has a &#x60;pin&#x60; root element. |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

