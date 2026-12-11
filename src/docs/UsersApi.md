# openplexapi.UsersApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_my_plex_account**](UsersApi.md#get_my_plex_account) | **GET** /myplex/account | Get MyPlex Account
[**unclaim_my_plex_account**](UsersApi.md#unclaim_my_plex_account) | **DELETE** /myplex/account | Unclaim the server


# **get_my_plex_account**
> MyPlexStatusResponse get_my_plex_account()

Get MyPlex Account

Get PMS sign-in and remote-access mapping status in a MyPlex envelope.
Remote access is confirmed only when mappingState is mapped, mappingError
is empty, and reachabilityPending is false. Requires the admin's own token;
transient tokens are refused. Evidence: [PMS API 1.2.5](https://developer.plex.tv/pms/#tag/General/operation/myPlexGetAccount), PM-6210 and PM-6354.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.my_plex_status_response import MyPlexStatusResponse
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
    api_instance = openplexapi.UsersApi(api_client)

    try:
        # Get MyPlex Account
        api_response = api_instance.get_my_plex_account()
        print("The response of UsersApi->get_my_plex_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->get_my_plex_account: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MyPlexStatusResponse**](MyPlexStatusResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |
**403** | The token is not the admin&#39;s own token; transient tokens are refused. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unclaim_my_plex_account**
> MyPlexStatusResponse unclaim_my_plex_account()

Unclaim the server

Sign the server out of plex.tv, forgetting its linked account, certificate
and shared users until it is claimed again. Requires the admin's own token,
not a transient token. Evidence: [PMS API 1.2.5](https://developer.plex.tv/pms/#tag/General/operation/myPlexDeleteAccount), PM-6354.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.my_plex_status_response import MyPlexStatusResponse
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
    api_instance = openplexapi.UsersApi(api_client)

    try:
        # Unclaim the server
        api_response = api_instance.unclaim_my_plex_account()
        print("The response of UsersApi->unclaim_my_plex_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->unclaim_my_plex_account: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MyPlexStatusResponse**](MyPlexStatusResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Server unclaimed; returns its MyPlex status. |  -  |
**403** | The token is not the admin&#39;s own token; transient tokens are refused. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

