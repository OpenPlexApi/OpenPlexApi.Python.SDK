# openplexapi.PreferencesApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_all_preferences**](PreferencesApi.md#get_all_preferences) | **GET** /:/prefs | Get all preferences
[**get_preference**](PreferencesApi.md#get_preference) | **GET** /:/prefs/get | Get a preferences
[**preference_settings_get_id**](PreferencesApi.md#preference_settings_get_id) | **GET** /:/settings/{id} | Get a server setting
[**preference_settings_get_slash**](PreferencesApi.md#preference_settings_get_slash) | **GET** /:/settings | Get the server settings
[**preference_settings_patch_slash**](PreferencesApi.md#preference_settings_patch_slash) | **PATCH** /:/settings | Change server settings
[**set_preferences**](PreferencesApi.md#set_preferences) | **PUT** /:/prefs | Set preferences


# **get_all_preferences**
> MediaContainerWithSettings get_all_preferences()

Get all preferences

Get the list of all preferences

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_settings import MediaContainerWithSettings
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
    api_instance = openplexapi.PreferencesApi(api_client)

    try:
        # Get all preferences
        api_response = api_instance.get_all_preferences()
        print("The response of PreferencesApi->get_all_preferences:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PreferencesApi->get_all_preferences: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MediaContainerWithSettings**](MediaContainerWithSettings.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_preference**
> MediaContainerWithSettings get_preference(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, id=id)

Get a preferences

Get a single preference and value

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_settings import MediaContainerWithSettings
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
    api_instance = openplexapi.PreferencesApi(api_client)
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
    id = 'id_example' # str | The preference to fetch (optional)

    try:
        # Get a preferences
        api_response = api_instance.get_preference(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, id=id)
        print("The response of PreferencesApi->get_preference:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PreferencesApi->get_preference: %s\n" % e)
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
 **id** | **str**| The preference to fetch | [optional] 

### Return type

[**MediaContainerWithSettings**](MediaContainerWithSettings.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**404** | No preference with the provided name found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **preference_settings_get_id**
> SettingsResponse preference_settings_get_id(id)

Get a server setting

Get a single setting. A setting the caller may not see is answered for in the same way as one that does not exist. Evidence: [PMS API 1.2.5](https://developer.plex.tv/pms/#tag/Preferences/operation/preferenceSettingsGetId).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.settings_response import SettingsResponse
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
    api_instance = openplexapi.PreferencesApi(api_client)
    id = 'FriendlyName' # str | The id of the setting to fetch.

    try:
        # Get a server setting
        api_response = api_instance.preference_settings_get_id(id)
        print("The response of PreferencesApi->preference_settings_get_id:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PreferencesApi->preference_settings_get_id: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The id of the setting to fetch. | 

### Return type

[**SettingsResponse**](SettingsResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**404** | No setting has this id, or the caller may not see the one that does. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **preference_settings_get_slash**
> SettingsResponse preference_settings_get_slash(group=group, include_meta=include_meta)

Get the server settings

Get every setting the caller may see, in settings UI order. Admins see all; other callers see only settings they may read. Available in PMS API 1.2.4 and later. Evidence: [PMS API 1.2.5](https://developer.plex.tv/pms/#tag/Preferences/operation/preferenceSettingsGetSlash).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.settings_response import SettingsResponse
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
    api_instance = openplexapi.PreferencesApi(api_client)
    group = 'group_example' # str | Comma-separated groups; an empty value selects settings in no group. (optional)
    include_meta = 56 # int | Include metadata describing setting groups, categories, value types, flags, dependency conditions, and limitation types. (optional)

    try:
        # Get the server settings
        api_response = api_instance.preference_settings_get_slash(group=group, include_meta=include_meta)
        print("The response of PreferencesApi->preference_settings_get_slash:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PreferencesApi->preference_settings_get_slash: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group** | **str**| Comma-separated groups; an empty value selects settings in no group. | [optional] 
 **include_meta** | **int**| Include metadata describing setting groups, categories, value types, flags, dependency conditions, and limitation types. | [optional] 

### Return type

[**SettingsResponse**](SettingsResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | A requested group is not available on the server. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **preference_settings_patch_slash**
> SettingsResponse preference_settings_patch_slash(request_body)

Change server settings

Changes a batch atomically. Values are judged together; only settings visible to an admin may be changed, except protected settings. Dependency rules do not prevent a batch update of the named settings. Settings with a Limitation are rejected. A range requires both start and end; list entries retain their current values when an entry omits value. Evidence: [PMS API 1.2.5](https://developer.plex.tv/pms/#tag/Preferences/operation/preferenceSettingsPatchSlash), PM-5779, PM-6330 and PM-6329.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.settings_patch_request_value import SettingsPatchRequestValue
from openplexapi.models.settings_response import SettingsResponse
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
    api_instance = openplexapi.PreferencesApi(api_client)
    request_body = {"FriendlyName":"Living Room","ScheduledLibraryUpdateInterval":86400} # Dict[str, SettingsPatchRequestValue] | 

    try:
        # Change server settings
        api_response = api_instance.preference_settings_patch_slash(request_body)
        print("The response of PreferencesApi->preference_settings_patch_slash:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PreferencesApi->preference_settings_patch_slash: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **request_body** | [**Dict[str, SettingsPatchRequestValue]**](SettingsPatchRequestValue.md)|  | 

### Return type

[**SettingsResponse**](SettingsResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Every change was made; named settings are returned as they now stand. |  -  |
**400** | Nothing changed; rejected settings or one invalidBody error are returned. |  -  |
**403** | Caller is not an admin or batch names a protected setting; nothing changed. |  -  |
**500** | Changes could not be persisted; nothing was kept. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_preferences**
> set_preferences(x_plex_client_identifier, prefs, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Set preferences

Set a set of preferences in query parameters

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
    api_instance = openplexapi.PreferencesApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    prefs = {'key': {"FriendlyName":"My Server","ScheduledLibraryUpdateInterval":3600,"sendCrashReports":1}} # object | The preference key to retrieve or set
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)

    try:
        # Set preferences
        api_instance.set_preferences(x_plex_client_identifier, prefs, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
    except Exception as e:
        print("Exception when calling PreferencesApi->set_preferences: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **prefs** | [**object**](.md)| The preference key to retrieve or set | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 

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
**400** | Attempt to set a preferences that doesn&#39;t exist |  -  |
**403** | Attempt to set a preferences that doesn&#39;t exist |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

