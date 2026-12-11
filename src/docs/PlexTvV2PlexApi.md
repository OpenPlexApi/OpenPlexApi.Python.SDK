# openplexapi.PlexTvV2PlexApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_server_resources**](PlexTvV2PlexApi.md#get_server_resources) | **GET** /resources | Get Server Resources


# **get_server_resources**
> List[PlexDevice] get_server_resources(x_plex_client_identifier, include_https=include_https, include_relay=include_relay, include_ipv6=include_ipv6)

Get Server Resources

Get resource records, including server access tokens and advertised connections.
Reaparr requests this route both without connection flags and with
`includeHttps=1&includeRelay=1&includeIPv6=1`, then combines connection data.
These flags select connection variants; they do not establish that a resource
is reachable or that the account can access every advertised server.
See the [pinned consumer](https://github.com/Reaparr/Reaparr/blob/3727dc99bcd3096f456831e1e858886a8018d419/src/PlexApi/PlexAccount/GetAccessiblePlexServers/GetAccessiblePlexServersCommandHandler.cs).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.plex_device import PlexDevice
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
    api_instance = openplexapi.PlexTvV2PlexApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    include_https = openplexapi.BoolInt() # BoolInt | Include Https entries in the results (optional)
    include_relay = openplexapi.BoolInt() # BoolInt | Include relay connections in the results. An HTTPS connection is not necessarily a relay; inspect its relay flag. (optional)
    include_ipv6 = openplexapi.BoolInt() # BoolInt | Include IPv6 entries in the results (optional)

    try:
        # Get Server Resources
        api_response = api_instance.get_server_resources(x_plex_client_identifier, include_https=include_https, include_relay=include_relay, include_ipv6=include_ipv6)
        print("The response of PlexTvV2PlexApi->get_server_resources:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlexTvV2PlexApi->get_server_resources: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **include_https** | [**BoolInt**](.md)| Include Https entries in the results | [optional] 
 **include_relay** | [**BoolInt**](.md)| Include relay connections in the results. An HTTPS connection is not necessarily a relay; inspect its relay flag. | [optional] 
 **include_ipv6** | [**BoolInt**](.md)| Include IPv6 entries in the results | [optional] 

### Return type

[**List[PlexDevice]**](PlexDevice.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | List of Plex Devices. This includes Plex hosted servers and clients |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Returned if the X-Plex-Token is missing from the header or query. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

