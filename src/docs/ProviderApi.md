# openplexapi.ProviderApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_provider**](ProviderApi.md#add_provider) | **POST** /media/providers | Add a media provider
[**delete_media_provider**](ProviderApi.md#delete_media_provider) | **DELETE** /media/providers/{provider} | Delete a media provider
[**delete_metadata_agent_provider**](ProviderApi.md#delete_metadata_agent_provider) | **DELETE** /media/providers/metadata/{providerId} | Delete a metadata agent provider
[**delete_metadata_agent_provider_group**](ProviderApi.md#delete_metadata_agent_provider_group) | **DELETE** /media/providers/metadata/group/{groupId} | Delete a metadata agent provider group
[**delete_metadata_agent_provider_group_item**](ProviderApi.md#delete_metadata_agent_provider_group_item) | **DELETE** /media/providers/metadata/group/{groupId}/items/{providerId} | Delete a metadata agent provider group item
[**get_metadata_agent_provider**](ProviderApi.md#get_metadata_agent_provider) | **GET** /media/providers/metadata/{providerId} | Get a metadata agent provider
[**get_metadata_agent_provider_group**](ProviderApi.md#get_metadata_agent_provider_group) | **GET** /media/providers/metadata/group/{groupId} | Get a metadata agent provider group
[**get_metadata_agent_provider_groups**](ProviderApi.md#get_metadata_agent_provider_groups) | **GET** /media/providers/metadata/group | Get metadata agent provider groups
[**get_metadata_agent_providers**](ProviderApi.md#get_metadata_agent_providers) | **GET** /media/providers/metadata | Get metadata agent providers
[**list_providers**](ProviderApi.md#list_providers) | **GET** /media/providers | Get the list of available media providers
[**post_metadata_agent_provider_groups**](ProviderApi.md#post_metadata_agent_provider_groups) | **POST** /media/providers/metadata/group | Add a metadata agent provider group
[**post_metadata_agent_providers**](ProviderApi.md#post_metadata_agent_providers) | **POST** /media/providers/metadata | Add a metadata agent provider
[**put_metadata_agent_provider**](ProviderApi.md#put_metadata_agent_provider) | **PUT** /media/providers/metadata/{providerId} | Modify a metadata agent provider
[**put_metadata_agent_provider_group**](ProviderApi.md#put_metadata_agent_provider_group) | **PUT** /media/providers/metadata/group/{groupId} | Modify a metadata agent provider group
[**put_metadata_agent_provider_group_item**](ProviderApi.md#put_metadata_agent_provider_group_item) | **PUT** /media/providers/metadata/group/{groupId}/items/{providerId} | Modify a metadata agent provider group&#39;s items
[**refresh_providers**](ProviderApi.md#refresh_providers) | **POST** /media/providers/refresh | Refresh media providers


# **add_provider**
> add_provider(x_plex_client_identifier, url, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Add a media provider

This endpoint registers a media provider with the server. Once registered, the media server acts as a reverse proxy to the provider, allowing both local and remote providers to work.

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
    api_instance = openplexapi.ProviderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    url = 'url_example' # str | The URL of the media provider to add.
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
        # Add a media provider
        api_instance.add_provider(x_plex_client_identifier, url, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
    except Exception as e:
        print("Exception when calling ProviderApi->add_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **url** | **str**| The URL of the media provider to add. | 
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
**400** | Bad Request - Invalid parameters or malformed request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_media_provider**
> SuccessResponse delete_media_provider(x_plex_client_identifier, provider, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Delete a media provider

Deletes a media provider with the given id

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.success_response import SuccessResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    provider = 'provider_example' # str | The ID of the media provider to delete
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
        # Delete a media provider
        api_response = api_instance.delete_media_provider(x_plex_client_identifier, provider, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ProviderApi->delete_media_provider:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->delete_media_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **provider** | **str**| The ID of the media provider to delete | 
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

[**SuccessResponse**](SuccessResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successfully deleted delete a media provider |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**403** | Cannot delete a provider which is a child of another provider |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_metadata_agent_provider**
> delete_metadata_agent_provider(provider_id)

Delete a metadata agent provider

Delete the provider. The request fails when the provider is used by a metadata provider group. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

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
    api_instance = openplexapi.ProviderApi(api_client)
    provider_id = 56 # int | Numeric identifier of the metadata provider.

    try:
        # Delete a metadata agent provider
        api_instance.delete_metadata_agent_provider(provider_id)
    except Exception as e:
        print("Exception when calling ProviderApi->delete_metadata_agent_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider_id** | **int**| Numeric identifier of the metadata provider. | 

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
**400** | Bad Request |  -  |
**403** | Cannot delete a provider currently used in a group |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_metadata_agent_provider_group**
> delete_metadata_agent_provider_group(group_id)

Delete a metadata agent provider group

Delete the group and any provider group items associated with it. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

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
    api_instance = openplexapi.ProviderApi(api_client)
    group_id = 56 # int | Numeric identifier of the metadata provider group.

    try:
        # Delete a metadata agent provider group
        api_instance.delete_metadata_agent_provider_group(group_id)
    except Exception as e:
        print("Exception when calling ProviderApi->delete_metadata_agent_provider_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **int**| Numeric identifier of the metadata provider group. | 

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
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_metadata_agent_provider_group_item**
> delete_metadata_agent_provider_group_item(group_id, provider_id)

Delete a metadata agent provider group item

Delete the specified provider from the group. The primary provider cannot be removed. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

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
    api_instance = openplexapi.ProviderApi(api_client)
    group_id = 56 # int | Numeric identifier of the metadata provider group.
    provider_id = 56 # int | Numeric identifier of the metadata provider.

    try:
        # Delete a metadata agent provider group item
        api_instance.delete_metadata_agent_provider_group_item(group_id, provider_id)
    except Exception as e:
        print("Exception when calling ProviderApi->delete_metadata_agent_provider_group_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **int**| Numeric identifier of the metadata provider group. | 
 **provider_id** | **int**| Numeric identifier of the metadata provider. | 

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
**403** | Cannot delete the primary provider of a group. |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_metadata_agent_provider**
> MetadataAgentProviderResponse get_metadata_agent_provider(provider_id)

Get a metadata agent provider

Return the metadata provider with the specified identifier. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_response import MetadataAgentProviderResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    provider_id = 56 # int | Numeric identifier of the metadata provider.

    try:
        # Get a metadata agent provider
        api_response = api_instance.get_metadata_agent_provider(provider_id)
        print("The response of ProviderApi->get_metadata_agent_provider:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->get_metadata_agent_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider_id** | **int**| Numeric identifier of the metadata provider. | 

### Return type

[**MetadataAgentProviderResponse**](MetadataAgentProviderResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Metadata provider |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_metadata_agent_provider_group**
> MetadataAgentProviderGroupResponse get_metadata_agent_provider_group(group_id)

Get a metadata agent provider group

Return the metadata provider group with the specified identifier. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_group_response import MetadataAgentProviderGroupResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    group_id = 56 # int | Numeric identifier of the metadata provider group.

    try:
        # Get a metadata agent provider group
        api_response = api_instance.get_metadata_agent_provider_group(group_id)
        print("The response of ProviderApi->get_metadata_agent_provider_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->get_metadata_agent_provider_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **int**| Numeric identifier of the metadata provider group. | 

### Return type

[**MetadataAgentProviderGroupResponse**](MetadataAgentProviderGroupResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Metadata provider group |  -  |
**404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_metadata_agent_provider_groups**
> MetadataAgentProviderGroupResponse get_metadata_agent_provider_groups()

Get metadata agent provider groups

Return metadata provider groups available to this PMS. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_group_response import MetadataAgentProviderGroupResponse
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
    api_instance = openplexapi.ProviderApi(api_client)

    try:
        # Get metadata agent provider groups
        api_response = api_instance.get_metadata_agent_provider_groups()
        print("The response of ProviderApi->get_metadata_agent_provider_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->get_metadata_agent_provider_groups: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MetadataAgentProviderGroupResponse**](MetadataAgentProviderGroupResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Metadata provider groups |  -  |
**4XX** | Client request or admin authorization rejected. The official listing operation does not specify individual error status codes or bodies. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_metadata_agent_providers**
> MetadataAgentProviderResponse get_metadata_agent_providers(metadata_types=metadata_types)

Get metadata agent providers

Return metadata providers available to this PMS, optionally filtered by metadata type. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_response import MetadataAgentProviderResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    metadata_types = [56] # List[int] | Comma-separated numeric metadata types used to filter providers; if omitted, no type filter is applied. (optional)

    try:
        # Get metadata agent providers
        api_response = api_instance.get_metadata_agent_providers(metadata_types=metadata_types)
        print("The response of ProviderApi->get_metadata_agent_providers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->get_metadata_agent_providers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **metadata_types** | [**List[int]**](int.md)| Comma-separated numeric metadata types used to filter providers; if omitted, no type filter is applied. | [optional] 

### Return type

[**MetadataAgentProviderResponse**](MetadataAgentProviderResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Metadata providers |  -  |
**4XX** | Client request or admin authorization rejected. The official listing operation does not specify individual error status codes or bodies. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_providers**
> ProvidersResponse list_providers(include_storage=include_storage)

Get the list of available media providers

Get available media providers for this PMS, generally the library and EPG
when DVR is configured. The official PMS API 1.2.5 example's nesting is
independently corroborated by the JSON Providers decoder in
[cplieger/plexapi at 05d4215a21a4388dcf2bb3e45022a29372ca1ff5](https://github.com/cplieger/plexapi/blob/05d4215a21a4388dcf2bb3e45022a29372ca1ff5/server.go)
and its MediaProviders/MediaProvider/ProviderFeature models in types.go.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.providers_response import ProvidersResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    include_storage = 56 # int | Request library duration/storage totals, as sent by LibrarySection._getTotalDurationStorage in Python PlexAPI revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd. (optional)

    try:
        # Get the list of available media providers
        api_response = api_instance.list_providers(include_storage=include_storage)
        print("The response of ProviderApi->list_providers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->list_providers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **include_storage** | **int**| Request library duration/storage totals, as sent by LibrarySection._getTotalDurationStorage in Python PlexAPI revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd. | [optional] 

### Return type

[**ProvidersResponse**](ProvidersResponse.md)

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

# **post_metadata_agent_provider_groups**
> MetadataAgentProviderGroupResponse post_metadata_agent_provider_groups(title, primary_identifier)

Add a metadata agent provider group

Create a provider group and its item for the provider identified by primaryIdentifier. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_group_response import MetadataAgentProviderGroupResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    title = 'title_example' # str | Title of the provider group.
    primary_identifier = 'primary_identifier_example' # str | Identifier of the provider that will be primary for the group.

    try:
        # Add a metadata agent provider group
        api_response = api_instance.post_metadata_agent_provider_groups(title, primary_identifier)
        print("The response of ProviderApi->post_metadata_agent_provider_groups:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->post_metadata_agent_provider_groups: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **title** | **str**| Title of the provider group. | 
 **primary_identifier** | **str**| Identifier of the provider that will be primary for the group. | 

### Return type

[**MetadataAgentProviderGroupResponse**](MetadataAgentProviderGroupResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Created provider group |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **post_metadata_agent_providers**
> MetadataAgentProviderResponse post_metadata_agent_providers(uri)

Add a metadata agent provider

Register a metadata provider. The provider URI must respond with a valid MediaProvider response. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_response import MetadataAgentProviderResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    uri = 'uri_example' # str | URI of the metadata provider to register.

    try:
        # Add a metadata agent provider
        api_response = api_instance.post_metadata_agent_providers(uri)
        print("The response of ProviderApi->post_metadata_agent_providers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->post_metadata_agent_providers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uri** | **str**| URI of the metadata provider to register. | 

### Return type

[**MetadataAgentProviderResponse**](MetadataAgentProviderResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Registered metadata provider |  -  |
**400** | Bad Request |  -  |
**409** | A provider with the same identifier already exists |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_metadata_agent_provider**
> MetadataAgentProviderResponse put_metadata_agent_provider(provider_id, uri=uri)

Modify a metadata agent provider

Update the provider URI; the provider's response at that URI supplies its other properties. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_response import MetadataAgentProviderResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    provider_id = 56 # int | Numeric identifier of the metadata provider.
    uri = 'uri_example' # str | New URI of the metadata provider. (optional)

    try:
        # Modify a metadata agent provider
        api_response = api_instance.put_metadata_agent_provider(provider_id, uri=uri)
        print("The response of ProviderApi->put_metadata_agent_provider:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->put_metadata_agent_provider: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **provider_id** | **int**| Numeric identifier of the metadata provider. | 
 **uri** | **str**| New URI of the metadata provider. | [optional] 

### Return type

[**MetadataAgentProviderResponse**](MetadataAgentProviderResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated metadata provider |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_metadata_agent_provider_group**
> MetadataAgentProviderGroupResponse put_metadata_agent_provider_group(group_id, title=title)

Modify a metadata agent provider group

Update the title of the specified metadata provider group. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_group_response import MetadataAgentProviderGroupResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    group_id = 56 # int | Numeric identifier of the metadata provider group.
    title = 'title_example' # str | New title of the provider group. (optional)

    try:
        # Modify a metadata agent provider group
        api_response = api_instance.put_metadata_agent_provider_group(group_id, title=title)
        print("The response of ProviderApi->put_metadata_agent_provider_group:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->put_metadata_agent_provider_group: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **int**| Numeric identifier of the metadata provider group. | 
 **title** | **str**| New title of the provider group. | [optional] 

### Return type

[**MetadataAgentProviderGroupResponse**](MetadataAgentProviderGroupResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Updated provider group |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **put_metadata_agent_provider_group_item**
> MetadataAgentProviderGroupItemResponse put_metadata_agent_provider_group_item(group_id, provider_id, after=after)

Modify a metadata agent provider group's items

Assign the provider to the group if it is not already present. For an existing item, `after` moves it relative to the item with the specified group-item ID. Use `-1` to move it to the beginning. Based on the [PMS API reference 1.2.5](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.metadata_agent_provider_group_item_response import MetadataAgentProviderGroupItemResponse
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
    api_instance = openplexapi.ProviderApi(api_client)
    group_id = 56 # int | Numeric identifier of the metadata provider group.
    provider_id = 56 # int | Numeric identifier of the metadata provider.
    after = 3.4 # float | ID of the group item to place this item after; movement applies only to existing group items; `-1` places it first. (optional)

    try:
        # Modify a metadata agent provider group's items
        api_response = api_instance.put_metadata_agent_provider_group_item(group_id, provider_id, after=after)
        print("The response of ProviderApi->put_metadata_agent_provider_group_item:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ProviderApi->put_metadata_agent_provider_group_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **group_id** | **int**| Numeric identifier of the metadata provider group. | 
 **provider_id** | **int**| Numeric identifier of the metadata provider. | 
 **after** | **float**| ID of the group item to place this item after; movement applies only to existing group items; &#x60;-1&#x60; places it first. | [optional] 

### Return type

[**MetadataAgentProviderGroupItemResponse**](MetadataAgentProviderGroupItemResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Provider group item |  -  |
**400** | Bad Request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **refresh_providers**
> refresh_providers()

Refresh media providers

Refresh all known media providers. This is useful in case a provider has updated features.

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
    api_instance = openplexapi.ProviderApi(api_client)

    try:
        # Refresh media providers
        api_instance.refresh_providers()
    except Exception as e:
        print("Exception when calling ProviderApi->refresh_providers: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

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
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

