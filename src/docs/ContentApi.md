# openplexapi.ContentApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_albums**](ContentApi.md#get_albums) | **GET** /library/sections/{sectionId}/albums | Set section albums
[**get_all_leaves**](ContentApi.md#get_all_leaves) | **GET** /library/sections/{sectionId}/allLeaves | Get section leaves
[**get_arts**](ContentApi.md#get_arts) | **GET** /library/sections/{sectionId}/arts | Set section artwork
[**get_categories**](ContentApi.md#get_categories) | **GET** /library/sections/{sectionId}/categories | Set section categories
[**get_cluster**](ContentApi.md#get_cluster) | **GET** /library/sections/{sectionId}/cluster | Set section clusters
[**get_collection_image**](ContentApi.md#get_collection_image) | **GET** /library/collections/{collectionId}/composite/{updatedAt} | Get a collection&#39;s image
[**get_collection_items**](ContentApi.md#get_collection_items) | **GET** /library/collections/{collectionId}/items | Get items in a collection
[**get_folders**](ContentApi.md#get_folders) | **GET** /library/sections/{sectionId}/location | Get all folder locations
[**get_metadata_item**](ContentApi.md#get_metadata_item) | **GET** /library/metadata/{ids} | Get a metadata item
[**get_sonic_path**](ContentApi.md#get_sonic_path) | **GET** /library/sections/{sectionId}/computePath | Similar tracks to transition from one to another
[**get_sonically_similar**](ContentApi.md#get_sonically_similar) | **GET** /library/sections/{sectionId}/nearest | The nearest audio tracks
[**list_content**](ContentApi.md#list_content) | **GET** /library/sections/{sectionId}/all | Get items in the section
[**list_moments**](ContentApi.md#list_moments) | **GET** /library/sections/{sectionId}/moment | Set section moments


# **get_albums**
> MediaContainerWithMetadata get_albums(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Set section albums

Get all albums in a music section

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_metadata import MediaContainerWithMetadata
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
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
        # Set section albums
        api_response = api_instance.get_albums(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ContentApi->get_albums:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_albums: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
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

[**MediaContainerWithMetadata**](MediaContainerWithMetadata.md)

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

# **get_all_leaves**
> SectionLeavesResponse get_all_leaves(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_container_start=x_plex_container_start, x_plex_container_size=x_plex_container_size, include_guids=include_guids, sort=sort)

Get section leaves

Get all leaves in a section (such as episodes in a show section)

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.section_leaves_response import SectionLeavesResponse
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    x_plex_container_start = 56 # int | Requested page offset, as sent by the pinned Tracearr getLibraryLeaves consumer. (optional)
    x_plex_container_size = 56 # int | Requested page size; no server default is inferred from the consumer. (optional)
    include_guids = 56 # int | Request external GUIDs for section leaves; this does not guarantee their presence on each item. (optional)
    sort = 'sort_example' # str | Sort expression; the pinned Tracearr incremental-leaf consumer sends updatedAt:desc. No default or exhaustive sort-key set is inferred. (optional)

    try:
        # Get section leaves
        api_response = api_instance.get_all_leaves(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_container_start=x_plex_container_start, x_plex_container_size=x_plex_container_size, include_guids=include_guids, sort=sort)
        print("The response of ContentApi->get_all_leaves:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_all_leaves: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **x_plex_container_start** | **int**| Requested page offset, as sent by the pinned Tracearr getLibraryLeaves consumer. | [optional] 
 **x_plex_container_size** | **int**| Requested page size; no server default is inferred from the consumer. | [optional] 
 **include_guids** | **int**| Request external GUIDs for section leaves; this does not guarantee their presence on each item. | [optional] 
 **sort** | **str**| Sort expression; the pinned Tracearr incremental-leaf consumer sends updatedAt:desc. No default or exhaustive sort-key set is inferred. | [optional] 

### Return type

[**SectionLeavesResponse**](SectionLeavesResponse.md)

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

# **get_arts**
> MediaContainerWithArtwork get_arts(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Set section artwork

Get artwork for a library section

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_artwork import MediaContainerWithArtwork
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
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
        # Set section artwork
        api_response = api_instance.get_arts(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ContentApi->get_arts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_arts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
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

[**MediaContainerWithArtwork**](MediaContainerWithArtwork.md)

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

# **get_categories**
> MediaContainerWithArtwork get_categories(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Set section categories

Get categories in a library section

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_artwork import MediaContainerWithArtwork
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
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
        # Set section categories
        api_response = api_instance.get_categories(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ContentApi->get_categories:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_categories: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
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

[**MediaContainerWithArtwork**](MediaContainerWithArtwork.md)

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

# **get_cluster**
> MediaContainerWithArtwork get_cluster(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Set section clusters

Get clusters in a library section (typically for photos)

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_artwork import MediaContainerWithArtwork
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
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
        # Set section clusters
        api_response = api_instance.get_cluster(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ContentApi->get_cluster:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_cluster: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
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

[**MediaContainerWithArtwork**](MediaContainerWithArtwork.md)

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

# **get_collection_image**
> bytes get_collection_image(x_plex_client_identifier, collection_id, updated_at, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, composite=composite)

Get a collection's image

Get an image for the collection based on the items within

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.get_collection_image_composite_parameter import GetCollectionImageCompositeParameter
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    collection_id = 56 # int | The collection id
    updated_at = 56 # int | The update time of the image.  Used for busting cache.
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    composite = openplexapi.GetCollectionImageCompositeParameter() # GetCollectionImageCompositeParameter |  (optional)

    try:
        # Get a collection's image
        api_response = api_instance.get_collection_image(x_plex_client_identifier, collection_id, updated_at, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, composite=composite)
        print("The response of ContentApi->get_collection_image:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_collection_image: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **collection_id** | **int**| The collection id | 
 **updated_at** | **int**| The update time of the image.  Used for busting cache. | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **composite** | [**GetCollectionImageCompositeParameter**](.md)|  | [optional] 

### Return type

**bytes**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: image/jpeg, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**404** | Collection not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_collection_items**
> MediaContainerWithMetadata get_collection_items(x_plex_client_identifier, collection_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get items in a collection

Get items in a collection.  Note if this collection contains more than 100 items, paging must be used.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_metadata import MediaContainerWithMetadata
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    collection_id = 56 # int | The collection id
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
        # Get items in a collection
        api_response = api_instance.get_collection_items(x_plex_client_identifier, collection_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ContentApi->get_collection_items:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_collection_items: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **collection_id** | **int**| The collection id | 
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

[**MediaContainerWithMetadata**](MediaContainerWithMetadata.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**404** | Collection not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_folders**
> LibraryLocationsResponse get_folders(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get all folder locations

Get all folder locations of the media in a section

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.library_locations_response import LibraryLocationsResponse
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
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
        # Get all folder locations
        api_response = api_instance.get_folders(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ContentApi->get_folders:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_folders: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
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

[**LibraryLocationsResponse**](LibraryLocationsResponse.md)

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

# **get_metadata_item**
> LibraryMetadataDetailResponse get_metadata_item(x_plex_client_identifier, ids, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_pms_api_version=x_plex_pms_api_version, async_check_files=async_check_files, async_refresh_local_media_agent=async_refresh_local_media_agent, async_refresh_analysis=async_refresh_analysis, check_files=check_files, skip_refresh=skip_refresh, check_file_availability=check_file_availability, async_augment_metadata=async_augment_metadata, augment_count=augment_count, include_markers=include_markers, include_guids=include_guids, include_chapters=include_chapters, include_external_media=include_external_media, include_extras=include_extras, include_related=include_related, include_on_deck=include_on_deck, include_popular_leaves=include_popular_leaves, include_reviews=include_reviews, include_stations=include_stations, include_all_concerts=include_all_concerts, include_bandwidths=include_bandwidths, include_children=include_children, include_concerts=include_concerts, include_geolocation=include_geolocation, include_loudness_ramps=include_loudness_ramps, include_preferences=include_preferences, include_related_count=include_related_count, include_fields=include_fields, exclude_elements=exclude_elements, exclude_fields=exclude_fields)

Get a metadata item

Get one or more library items by ID, with the metadata and available expansions for each item.
On PMS 1.43.5.11079 (JSON, API 1.0.0), `excludeFields=title,summary` omitted those two fields on the tested movie without removing its external IDs or nested media. Field selection is a request, not a guarantee; see [Plex API Info](https://developer.plex.tv/pms/#section/API-Info).
Additional expansion selectors below are emitted by PlexObject._buildDetailsKey
and PlexPartialObject._INCLUDES in
[Python PlexAPI at 2423fbfff7cb293b58dc2007806dfdeb3233e2bd](https://github.com/pkkid/python-plexapi/blob/2423fbfff7cb293b58dc2007806dfdeb3233e2bd/plexapi/base.py).
Their presence does not guarantee a corresponding response field or establish server defaults.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
from openplexapi.models.library_metadata_detail_response import LibraryMetadataDetailResponse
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    ids = '42,43' # str | Comma-separated list of IDs
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    x_plex_pms_api_version = '1.0' # str | The PMS API version requested by the client. If omitted, the server assumes `0.0`. Use `1.0` for the published PMS API response customization behavior. (optional)
    async_check_files = 0 # BoolInt | Determines if file check should be performed asynchronously.  An activity is created to indicate progress.  Default is false. (optional) (default to 0)
    async_refresh_local_media_agent = 0 # BoolInt | Determines if local media agent refresh should be performed asynchronously.  An activity is created to indicate progress.  Default is false. (optional) (default to 0)
    async_refresh_analysis = 0 # BoolInt | Determines if analysis refresh should be performed asynchronously.  An activity is created to indicate progress.  Default is false. (optional) (default to 0)
    check_files = 0 # BoolInt | Determines if file check should be performed synchronously.  Specifying `asyncCheckFiles` will cause this option to be ignored.  Default is false. (optional) (default to 0)
    skip_refresh = 0 # BoolInt | Determines if synchronous local media agent and analysis refresh should be skipped.  Specifying async versions will cause synchronous versions to be skipped.  Default is false. (optional) (default to 0)
    check_file_availability = 0 # BoolInt | Determines if file existence check should be performed synchronously.  Specifying `checkFiles` will imply this option.  Default is false. (optional) (default to 0)
    async_augment_metadata = 0 # BoolInt | Add metadata augmentations.  An activity is created to indicate progress.  Option will be ignored if specified by non-admin or if multiple metadata items are requested.  Default is false. (optional) (default to 0)
    augment_count = 0 # BoolInt | Number of augmentations to add.  Requires `asyncAugmentMetadata` to be specified. (optional) (default to 0)
    include_markers = True # bool | Include intro/credits marker fields when available; the field is omitted when unavailable or not included. (optional)
    include_guids = True # bool | Request external IDs in `Guid`, a separate field from the item's `guid` string. On PMS 1.43.5.11079 a matched movie returned `Guid` even when the parameter was omitted or false. An unmatched movie had no `Guid` array when requested. (optional)
    include_chapters = True # bool | Include chapter data when available; chapter fields may otherwise be omitted. (optional)
    include_external_media = True # bool | Include external/online media when available; the corresponding data may otherwise be omitted. (optional)
    include_extras = True # bool | Include trailers, behind-the-scenes, and other extras when available. (optional)
    include_related = True # bool | Include related items when available. (optional)
    include_on_deck = True # bool | Include On Deck data when available. (optional)
    include_popular_leaves = True # bool | Include popular episodes when available. (optional)
    include_reviews = True # bool | Include user reviews when available. (optional)
    include_stations = True # bool | Include radio station data when available. (optional)
    include_all_concerts = 56 # int | All-concerts expansion selector supported by the pinned consumer. (optional)
    include_bandwidths = 56 # int | Bandwidth expansion selector supported by the pinned consumer. (optional)
    include_children = 56 # int | Child-item expansion selector supported by the pinned consumer. (optional)
    include_concerts = 56 # int | Concert expansion selector supported by the pinned consumer. (optional)
    include_geolocation = 56 # int | Geolocation expansion selector supported by the pinned consumer. (optional)
    include_loudness_ramps = 56 # int | Loudness-ramp expansion selector supported by the pinned consumer. (optional)
    include_preferences = 56 # int | Preference expansion selector supported by the pinned consumer. (optional)
    include_related_count = 56 # int | Related-item count selector supported by the pinned consumer. (optional)
    include_fields = 'include_fields_example' # str | Comma-separated field selection supplied by the pinned consumer, for example thumbBlurHash,artBlurHash. (optional)
    exclude_elements = 'exclude_elements_example' # str | Comma-separated list of response elements to omit. (optional)
    exclude_fields = 'exclude_fields_example' # str | Comma-separated list of metadata fields to omit. (optional)

    try:
        # Get a metadata item
        api_response = api_instance.get_metadata_item(x_plex_client_identifier, ids, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_pms_api_version=x_plex_pms_api_version, async_check_files=async_check_files, async_refresh_local_media_agent=async_refresh_local_media_agent, async_refresh_analysis=async_refresh_analysis, check_files=check_files, skip_refresh=skip_refresh, check_file_availability=check_file_availability, async_augment_metadata=async_augment_metadata, augment_count=augment_count, include_markers=include_markers, include_guids=include_guids, include_chapters=include_chapters, include_external_media=include_external_media, include_extras=include_extras, include_related=include_related, include_on_deck=include_on_deck, include_popular_leaves=include_popular_leaves, include_reviews=include_reviews, include_stations=include_stations, include_all_concerts=include_all_concerts, include_bandwidths=include_bandwidths, include_children=include_children, include_concerts=include_concerts, include_geolocation=include_geolocation, include_loudness_ramps=include_loudness_ramps, include_preferences=include_preferences, include_related_count=include_related_count, include_fields=include_fields, exclude_elements=exclude_elements, exclude_fields=exclude_fields)
        print("The response of ContentApi->get_metadata_item:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_metadata_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **ids** | **str**| Comma-separated list of IDs | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **x_plex_pms_api_version** | **str**| The PMS API version requested by the client. If omitted, the server assumes &#x60;0.0&#x60;. Use &#x60;1.0&#x60; for the published PMS API response customization behavior. | [optional] 
 **async_check_files** | [**BoolInt**](.md)| Determines if file check should be performed asynchronously.  An activity is created to indicate progress.  Default is false. | [optional] [default to 0]
 **async_refresh_local_media_agent** | [**BoolInt**](.md)| Determines if local media agent refresh should be performed asynchronously.  An activity is created to indicate progress.  Default is false. | [optional] [default to 0]
 **async_refresh_analysis** | [**BoolInt**](.md)| Determines if analysis refresh should be performed asynchronously.  An activity is created to indicate progress.  Default is false. | [optional] [default to 0]
 **check_files** | [**BoolInt**](.md)| Determines if file check should be performed synchronously.  Specifying &#x60;asyncCheckFiles&#x60; will cause this option to be ignored.  Default is false. | [optional] [default to 0]
 **skip_refresh** | [**BoolInt**](.md)| Determines if synchronous local media agent and analysis refresh should be skipped.  Specifying async versions will cause synchronous versions to be skipped.  Default is false. | [optional] [default to 0]
 **check_file_availability** | [**BoolInt**](.md)| Determines if file existence check should be performed synchronously.  Specifying &#x60;checkFiles&#x60; will imply this option.  Default is false. | [optional] [default to 0]
 **async_augment_metadata** | [**BoolInt**](.md)| Add metadata augmentations.  An activity is created to indicate progress.  Option will be ignored if specified by non-admin or if multiple metadata items are requested.  Default is false. | [optional] [default to 0]
 **augment_count** | [**BoolInt**](.md)| Number of augmentations to add.  Requires &#x60;asyncAugmentMetadata&#x60; to be specified. | [optional] [default to 0]
 **include_markers** | **bool**| Include intro/credits marker fields when available; the field is omitted when unavailable or not included. | [optional] 
 **include_guids** | **bool**| Request external IDs in &#x60;Guid&#x60;, a separate field from the item&#39;s &#x60;guid&#x60; string. On PMS 1.43.5.11079 a matched movie returned &#x60;Guid&#x60; even when the parameter was omitted or false. An unmatched movie had no &#x60;Guid&#x60; array when requested. | [optional] 
 **include_chapters** | **bool**| Include chapter data when available; chapter fields may otherwise be omitted. | [optional] 
 **include_external_media** | **bool**| Include external/online media when available; the corresponding data may otherwise be omitted. | [optional] 
 **include_extras** | **bool**| Include trailers, behind-the-scenes, and other extras when available. | [optional] 
 **include_related** | **bool**| Include related items when available. | [optional] 
 **include_on_deck** | **bool**| Include On Deck data when available. | [optional] 
 **include_popular_leaves** | **bool**| Include popular episodes when available. | [optional] 
 **include_reviews** | **bool**| Include user reviews when available. | [optional] 
 **include_stations** | **bool**| Include radio station data when available. | [optional] 
 **include_all_concerts** | **int**| All-concerts expansion selector supported by the pinned consumer. | [optional] 
 **include_bandwidths** | **int**| Bandwidth expansion selector supported by the pinned consumer. | [optional] 
 **include_children** | **int**| Child-item expansion selector supported by the pinned consumer. | [optional] 
 **include_concerts** | **int**| Concert expansion selector supported by the pinned consumer. | [optional] 
 **include_geolocation** | **int**| Geolocation expansion selector supported by the pinned consumer. | [optional] 
 **include_loudness_ramps** | **int**| Loudness-ramp expansion selector supported by the pinned consumer. | [optional] 
 **include_preferences** | **int**| Preference expansion selector supported by the pinned consumer. | [optional] 
 **include_related_count** | **int**| Related-item count selector supported by the pinned consumer. | [optional] 
 **include_fields** | **str**| Comma-separated field selection supplied by the pinned consumer, for example thumbBlurHash,artBlurHash. | [optional] 
 **exclude_elements** | **str**| Comma-separated list of response elements to omit. | [optional] 
 **exclude_fields** | **str**| Comma-separated list of metadata fields to omit. | [optional] 

### Return type

[**LibraryMetadataDetailResponse**](LibraryMetadataDetailResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Metadata for the requested items, with library section context when available. |  * X-Plex-Container-Start - Offset of the first returned item when pagination information is provided. <br>  * X-Plex-Container-Total-Size - Total size of the result set when reported. <br>  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_sonic_path**
> MediaContainerWithMetadata get_sonic_path(x_plex_client_identifier, section_id, start_id, end_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, count=count, max_distance=max_distance)

Similar tracks to transition from one to another

Get a list of audio tracks starting at one and ending at another which are similar across the path

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_metadata import MediaContainerWithMetadata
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
    start_id = 56 # int | The starting metadata item id
    end_id = 56 # int | The ending metadata item id
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    count = 56 # int | Limit results to count items (optional)
    max_distance = 3.4 # float | The maximum distance allowed along the path; defaults to 0.25 (optional)

    try:
        # Similar tracks to transition from one to another
        api_response = api_instance.get_sonic_path(x_plex_client_identifier, section_id, start_id, end_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, count=count, max_distance=max_distance)
        print("The response of ContentApi->get_sonic_path:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_sonic_path: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
 **start_id** | **int**| The starting metadata item id | 
 **end_id** | **int**| The ending metadata item id | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **count** | **int**| Limit results to count items | [optional] 
 **max_distance** | **float**| The maximum distance allowed along the path; defaults to 0.25 | [optional] 

### Return type

[**MediaContainerWithMetadata**](MediaContainerWithMetadata.md)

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

# **get_sonically_similar**
> MediaContainerWithMetadata get_sonically_similar(x_plex_client_identifier, section_id, values, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, type=type, limit=limit, max_distance=max_distance)

The nearest audio tracks

Get the nearest audio tracks to a particular analysis

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_metadata import MediaContainerWithMetadata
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
    values = [56] # List[int] | The music analysis to center the search.  Typically obtained from the `musicAnalysis` of a track
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    type = 56 # int | The metadata type to fetch (should be 10 for audio track) (optional)
    limit = 56 # int | The limit of the number of items to fetch; defaults to 50 (optional)
    max_distance = 3.4 # float | The maximum distance to search, defaults to 0.25 (optional)

    try:
        # The nearest audio tracks
        api_response = api_instance.get_sonically_similar(x_plex_client_identifier, section_id, values, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, type=type, limit=limit, max_distance=max_distance)
        print("The response of ContentApi->get_sonically_similar:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->get_sonically_similar: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
 **values** | [**List[int]**](int.md)| The music analysis to center the search.  Typically obtained from the &#x60;musicAnalysis&#x60; of a track | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **type** | **int**| The metadata type to fetch (should be 10 for audio track) | [optional] 
 **limit** | **int**| The limit of the number of items to fetch; defaults to 50 | [optional] 
 **max_distance** | **float**| The maximum distance to search, defaults to 0.25 | [optional] 

### Return type

[**MediaContainerWithMetadata**](MediaContainerWithMetadata.md)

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

# **list_content**
> LibrarySectionListingResponse list_content(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_pms_api_version=x_plex_pms_api_version, x_plex_container_start=x_plex_container_start, x_plex_container_size=x_plex_container_size, x_plex_container_start2=x_plex_container_start2, x_plex_container_size2=x_plex_container_size2, type=type, sort=sort, source_type=source_type, group=group, limit=limit, updated_at=updated_at, updated_at2=updated_at2, added_at=added_at, added_at2=added_at2, include_meta=include_meta, include_guids=include_guids, include_collections=include_collections, include_external_media=include_external_media, include_advanced=include_advanced, check_files=check_files, include_related=include_related, include_extras=include_extras, include_popular_leaves=include_popular_leaves, include_concerts=include_concerts, include_on_deck=include_on_deck, include_chapters=include_chapters, include_preferences=include_preferences, include_bandwidths=include_bandwidths, include_loudness_ramps=include_loudness_ramps, include_stations=include_stations, include_external_ids=include_external_ids, include_reviews=include_reviews, include_credits=include_credits, include_art=include_art, include_thumb=include_thumb, include_banner=include_banner, include_theme=include_theme, include_fields=include_fields, exclude_fields=exclude_fields, async_augment_metadata=async_augment_metadata, async_refresh_local_media_agent=async_refresh_local_media_agent, nocache=nocache, skip_refresh=skip_refresh, include_optional_elements=include_optional_elements, exclude_elements=exclude_elements, filters=filters, unwatched=unwatched, genre=genre, studio=studio, content_rating=content_rating, resolution=resolution, year=year, first_character=first_character)

Get items in the section

Get the items in a section, potentially filtering them.
When `includeCollections=1` is passed, the response may also contain `Collection` items.
Media filters are top-level query parameters, not a `mediaQuery` parameter.
For example, use `type=4&sort=titleSort:asc` to retrieve episodes in title order.
Plex also accepts advanced field/operator expressions as additional query keys.

For pagination, send `X-Plex-Container-Start` and `X-Plex-Container-Size` together. Check the returned offset and item count rather than assuming the requested size was honored. `totalSize`, when present, describes the result set, not the current page. See [Plex API Info](https://developer.plex.tv/pms/#section/API-Info).
The same pagination names can also be sent as HTTP headers, as used for
type-filtered listings by Tracearr revision 9c2277bbbf062f1bc7947800f666e08aa41dd861.
Use one pagination form per request; precedence when both forms are supplied
is not established by this evidence.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
from openplexapi.models.library_section_listing_response import LibrarySectionListingResponse
from openplexapi.models.media_type import MediaType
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | The id of the section
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    x_plex_pms_api_version = '1.0' # str | The PMS API version requested by the client. If omitted, the server assumes `0.0`. Use `1.0` for the published PMS API response customization behavior. (optional)
    x_plex_container_start = 0 # int | The index of the first item to return. If not specified, the first item will be returned. If the number of items exceeds the limit, the response will be paginated. By default this is 0 (optional) (default to 0)
    x_plex_container_size = 50 # int | Requested item count. The endpoint may impose a page size or return a different count. Where supported, use 0 to request the total without fetching items. (optional)
    x_plex_container_start2 = 56 # int | Requested page offset using the header pagination form. (optional)
    x_plex_container_size2 = 56 # int | Requested page size using the header pagination form. (optional)
    type = openplexapi.MediaType() # MediaType | The type of media to retrieve or filter by.  1 = movie 2 = show 3 = season 4 = episode 5 = trailer 7 = person 8 = artist 9 = album 10 = track 12 = clip 13 = photo 14 = photoalbum 15 = playlist 16 = playlistfolder 18 = collection  E.g. A movie library will not return anything with type 3 as there are no seasons for movie libraries (optional)
    sort = 'titleSort:asc' # str | Comma-separated fields to sort by, with optional modifiers such as `:desc` or `:nullsLast`. (optional)
    source_type = 56 # int | Default level to which fields refer in hierarchical media queries. (optional)
    group = 'group_example' # str | Field to group results by. (optional)
    limit = 56 # int | Cap the result set before pagination. You can page within that set; the reported total, when present, is bounded by the cap. (optional)
    updated_at = 1792000000 # int | Return current items whose updatedAt is strictly greater than this Unix timestamp in seconds. The query key is updatedAt>> (URL-encoded as updatedAt%3E%3E), for example updatedAt%3E%3E=1792000000. Items updated exactly at the supplied timestamp are excluded; overlap polling windows and deduplicate ratingKey values to avoid missing same-second updates. Verified for movies, episodes, and tracks on PMS 1.43.4.10903. Support on other server versions and library types may vary. This filters current items, not a durable change log: deleted items are not returned, and it does not guarantee that every file, part, or stream change updates the parent timestamp. (optional)
    updated_at2 = 1792054845 # int | Return current items whose updatedAt is strictly less than this Unix timestamp in seconds. The query key is updatedAt<< (URL-encoded as updatedAt%3C%3C), for example updatedAt%3C%3C=1792054845. Items updated exactly at the supplied timestamp are excluded. Combine with updatedAt>> to request a bounded interval; both conditions must match. Verified for movies on PMS 1.43.4.10903. Support on other server versions and library types may vary. This filters current items and does not provide an atomic snapshot, a replay cursor, or deleted items. (optional)
    added_at = 1791200000 # int | Return current items whose addedAt is strictly greater than this Unix timestamp in seconds. The query key is addedAt>> (URL-encoded as addedAt%3E%3E), for example addedAt%3E%3E=1791200000. Items added exactly at the supplied timestamp are excluded; overlap polling windows and deduplicate ratingKey values to avoid missing same-second additions. Verified for movies on PMS 1.43.4.10903. Support on other server versions and library types may vary. This filters surviving additions only; it does not identify later metadata updates or deleted items. (optional)
    added_at2 = 1791252847 # int | Return current items whose addedAt is strictly less than this Unix timestamp in seconds. The query key is addedAt<< (URL-encoded as addedAt%3C%3C), for example addedAt%3C%3C=1791252847. Items added exactly at the supplied timestamp are excluded. Combine with addedAt>> to request a bounded interval; both conditions must match. Support on server versions and library types may vary. This filters surviving additions only; it does not identify later metadata updates or deleted items, or provide an atomic snapshot. (optional)
    include_meta = 0 # BoolInt | Request the optional MediaContainer.Meta object describing the result. Its absence does not mean the listing contains no items. (optional) (default to 0)
    include_guids = 0 # BoolInt | Request the optional `Guid` array of external IDs on each item. This is distinct from the item's `guid` string. On PMS 1.43.5.11079 a matched movie omitted `Guid` by default and returned it with `includeGuids=1`; an unmatched result omitted it even when requested. (optional) (default to 0)
    include_collections = 0 # BoolInt | Include collection items in results (optional) (default to 0)
    include_external_media = 0 # BoolInt | Include external or online media (optional) (default to 0)
    include_advanced = 0 # BoolInt | Include advanced settings (optional) (default to 0)
    check_files = 0 # BoolInt | Verify file existence (optional) (default to 0)
    include_related = 0 # BoolInt | Include related items (optional) (default to 0)
    include_extras = 0 # BoolInt | Include trailers, behind-the-scenes, etc. (optional) (default to 0)
    include_popular_leaves = 0 # BoolInt | Include popular episodes (optional) (default to 0)
    include_concerts = 0 # BoolInt | Include concert items (optional) (default to 0)
    include_on_deck = 0 # BoolInt | Include On Deck status (optional) (default to 0)
    include_chapters = 0 # BoolInt | Include chapter markers (optional) (default to 0)
    include_preferences = 0 # BoolInt | Include user preferences (optional) (default to 0)
    include_bandwidths = 0 # BoolInt | Include bandwidth info (optional) (default to 0)
    include_loudness_ramps = 0 # BoolInt | Include loudness ramp data (optional) (default to 0)
    include_stations = 0 # BoolInt | Include radio station data (optional) (default to 0)
    include_external_ids = 0 # BoolInt | Include external GUIDs (optional) (default to 0)
    include_reviews = 0 # BoolInt | Include user reviews (optional) (default to 0)
    include_credits = 0 # BoolInt | Include full credits (optional) (default to 0)
    include_art = 0 # BoolInt | Force inclusion of artwork fields (optional) (default to 0)
    include_thumb = 0 # BoolInt | Force inclusion of thumbnail fields (optional) (default to 0)
    include_banner = 0 # BoolInt | Force inclusion of banner fields (optional) (default to 0)
    include_theme = 0 # BoolInt | Force inclusion of theme fields (optional) (default to 0)
    include_fields = 'ratingKey,updatedAt,size,totalSize,offset' # str | Comma-separated whitelist of fields to return. With PMS API version 1.0.0 or later, this projection also applies to container attributes. Include size,totalSize,offset alongside item fields when paging, for example ratingKey,updatedAt,size,totalSize,offset. Otherwise the response may omit the pagination attributes needed to determine whether the complete result has been retrieved. This filters attributes on nested objects too. For example, Genre can contain an empty object, and Media can contain only Part with its size. Use excludeElements to omit the elements themselves. (optional)
    exclude_fields = 'exclude_fields_example' # str | Blacklist of fields to omit (optional)
    async_augment_metadata = 0 # BoolInt | Async metadata augmentation (optional) (default to 0)
    async_refresh_local_media_agent = 0 # BoolInt | Async local media agent refresh (optional) (default to 0)
    nocache = 0 # BoolInt | Bypass cache (optional) (default to 0)
    skip_refresh = 0 # BoolInt | Skip synchronous refresh (optional) (default to 0)
    include_optional_elements = 'Stream' # str | Comma-separated list of optional elements to add to the response. Use `Stream` to request stream metadata within returned media parts. Unlike `includeElements`, this adds optional elements without excluding the normal response elements. (optional)
    exclude_elements = 'exclude_elements_example' # str | Comma-separated list of elements to exclude from the response (optional)
    filters = 'filters_example' # str | General filtering expression. (optional)
    unwatched = 0 # BoolInt | Filter to unwatched only (1 = true). (optional) (default to 0)
    genre = 'genre_example' # str | Filter by genre. (optional)
    studio = 'studio_example' # str | Filter by studio. (optional)
    content_rating = 'content_rating_example' # str | Filter by content rating. (optional)
    resolution = 'resolution_example' # str | Filter by resolution. (optional)
    year = 56 # int | Filter by year. (optional)
    first_character = 'first_character_example' # str | Filter by first character of title. (optional)

    try:
        # Get items in the section
        api_response = api_instance.list_content(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_pms_api_version=x_plex_pms_api_version, x_plex_container_start=x_plex_container_start, x_plex_container_size=x_plex_container_size, x_plex_container_start2=x_plex_container_start2, x_plex_container_size2=x_plex_container_size2, type=type, sort=sort, source_type=source_type, group=group, limit=limit, updated_at=updated_at, updated_at2=updated_at2, added_at=added_at, added_at2=added_at2, include_meta=include_meta, include_guids=include_guids, include_collections=include_collections, include_external_media=include_external_media, include_advanced=include_advanced, check_files=check_files, include_related=include_related, include_extras=include_extras, include_popular_leaves=include_popular_leaves, include_concerts=include_concerts, include_on_deck=include_on_deck, include_chapters=include_chapters, include_preferences=include_preferences, include_bandwidths=include_bandwidths, include_loudness_ramps=include_loudness_ramps, include_stations=include_stations, include_external_ids=include_external_ids, include_reviews=include_reviews, include_credits=include_credits, include_art=include_art, include_thumb=include_thumb, include_banner=include_banner, include_theme=include_theme, include_fields=include_fields, exclude_fields=exclude_fields, async_augment_metadata=async_augment_metadata, async_refresh_local_media_agent=async_refresh_local_media_agent, nocache=nocache, skip_refresh=skip_refresh, include_optional_elements=include_optional_elements, exclude_elements=exclude_elements, filters=filters, unwatched=unwatched, genre=genre, studio=studio, content_rating=content_rating, resolution=resolution, year=year, first_character=first_character)
        print("The response of ContentApi->list_content:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->list_content: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| The id of the section | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **x_plex_pms_api_version** | **str**| The PMS API version requested by the client. If omitted, the server assumes &#x60;0.0&#x60;. Use &#x60;1.0&#x60; for the published PMS API response customization behavior. | [optional] 
 **x_plex_container_start** | **int**| The index of the first item to return. If not specified, the first item will be returned. If the number of items exceeds the limit, the response will be paginated. By default this is 0 | [optional] [default to 0]
 **x_plex_container_size** | **int**| Requested item count. The endpoint may impose a page size or return a different count. Where supported, use 0 to request the total without fetching items. | [optional] 
 **x_plex_container_start2** | **int**| Requested page offset using the header pagination form. | [optional] 
 **x_plex_container_size2** | **int**| Requested page size using the header pagination form. | [optional] 
 **type** | [**MediaType**](.md)| The type of media to retrieve or filter by.  1 &#x3D; movie 2 &#x3D; show 3 &#x3D; season 4 &#x3D; episode 5 &#x3D; trailer 7 &#x3D; person 8 &#x3D; artist 9 &#x3D; album 10 &#x3D; track 12 &#x3D; clip 13 &#x3D; photo 14 &#x3D; photoalbum 15 &#x3D; playlist 16 &#x3D; playlistfolder 18 &#x3D; collection  E.g. A movie library will not return anything with type 3 as there are no seasons for movie libraries | [optional] 
 **sort** | **str**| Comma-separated fields to sort by, with optional modifiers such as &#x60;:desc&#x60; or &#x60;:nullsLast&#x60;. | [optional] 
 **source_type** | **int**| Default level to which fields refer in hierarchical media queries. | [optional] 
 **group** | **str**| Field to group results by. | [optional] 
 **limit** | **int**| Cap the result set before pagination. You can page within that set; the reported total, when present, is bounded by the cap. | [optional] 
 **updated_at** | **int**| Return current items whose updatedAt is strictly greater than this Unix timestamp in seconds. The query key is updatedAt&gt;&gt; (URL-encoded as updatedAt%3E%3E), for example updatedAt%3E%3E&#x3D;1792000000. Items updated exactly at the supplied timestamp are excluded; overlap polling windows and deduplicate ratingKey values to avoid missing same-second updates. Verified for movies, episodes, and tracks on PMS 1.43.4.10903. Support on other server versions and library types may vary. This filters current items, not a durable change log: deleted items are not returned, and it does not guarantee that every file, part, or stream change updates the parent timestamp. | [optional] 
 **updated_at2** | **int**| Return current items whose updatedAt is strictly less than this Unix timestamp in seconds. The query key is updatedAt&lt;&lt; (URL-encoded as updatedAt%3C%3C), for example updatedAt%3C%3C&#x3D;1792054845. Items updated exactly at the supplied timestamp are excluded. Combine with updatedAt&gt;&gt; to request a bounded interval; both conditions must match. Verified for movies on PMS 1.43.4.10903. Support on other server versions and library types may vary. This filters current items and does not provide an atomic snapshot, a replay cursor, or deleted items. | [optional] 
 **added_at** | **int**| Return current items whose addedAt is strictly greater than this Unix timestamp in seconds. The query key is addedAt&gt;&gt; (URL-encoded as addedAt%3E%3E), for example addedAt%3E%3E&#x3D;1791200000. Items added exactly at the supplied timestamp are excluded; overlap polling windows and deduplicate ratingKey values to avoid missing same-second additions. Verified for movies on PMS 1.43.4.10903. Support on other server versions and library types may vary. This filters surviving additions only; it does not identify later metadata updates or deleted items. | [optional] 
 **added_at2** | **int**| Return current items whose addedAt is strictly less than this Unix timestamp in seconds. The query key is addedAt&lt;&lt; (URL-encoded as addedAt%3C%3C), for example addedAt%3C%3C&#x3D;1791252847. Items added exactly at the supplied timestamp are excluded. Combine with addedAt&gt;&gt; to request a bounded interval; both conditions must match. Support on server versions and library types may vary. This filters surviving additions only; it does not identify later metadata updates or deleted items, or provide an atomic snapshot. | [optional] 
 **include_meta** | [**BoolInt**](.md)| Request the optional MediaContainer.Meta object describing the result. Its absence does not mean the listing contains no items. | [optional] [default to 0]
 **include_guids** | [**BoolInt**](.md)| Request the optional &#x60;Guid&#x60; array of external IDs on each item. This is distinct from the item&#39;s &#x60;guid&#x60; string. On PMS 1.43.5.11079 a matched movie omitted &#x60;Guid&#x60; by default and returned it with &#x60;includeGuids&#x3D;1&#x60;; an unmatched result omitted it even when requested. | [optional] [default to 0]
 **include_collections** | [**BoolInt**](.md)| Include collection items in results | [optional] [default to 0]
 **include_external_media** | [**BoolInt**](.md)| Include external or online media | [optional] [default to 0]
 **include_advanced** | [**BoolInt**](.md)| Include advanced settings | [optional] [default to 0]
 **check_files** | [**BoolInt**](.md)| Verify file existence | [optional] [default to 0]
 **include_related** | [**BoolInt**](.md)| Include related items | [optional] [default to 0]
 **include_extras** | [**BoolInt**](.md)| Include trailers, behind-the-scenes, etc. | [optional] [default to 0]
 **include_popular_leaves** | [**BoolInt**](.md)| Include popular episodes | [optional] [default to 0]
 **include_concerts** | [**BoolInt**](.md)| Include concert items | [optional] [default to 0]
 **include_on_deck** | [**BoolInt**](.md)| Include On Deck status | [optional] [default to 0]
 **include_chapters** | [**BoolInt**](.md)| Include chapter markers | [optional] [default to 0]
 **include_preferences** | [**BoolInt**](.md)| Include user preferences | [optional] [default to 0]
 **include_bandwidths** | [**BoolInt**](.md)| Include bandwidth info | [optional] [default to 0]
 **include_loudness_ramps** | [**BoolInt**](.md)| Include loudness ramp data | [optional] [default to 0]
 **include_stations** | [**BoolInt**](.md)| Include radio station data | [optional] [default to 0]
 **include_external_ids** | [**BoolInt**](.md)| Include external GUIDs | [optional] [default to 0]
 **include_reviews** | [**BoolInt**](.md)| Include user reviews | [optional] [default to 0]
 **include_credits** | [**BoolInt**](.md)| Include full credits | [optional] [default to 0]
 **include_art** | [**BoolInt**](.md)| Force inclusion of artwork fields | [optional] [default to 0]
 **include_thumb** | [**BoolInt**](.md)| Force inclusion of thumbnail fields | [optional] [default to 0]
 **include_banner** | [**BoolInt**](.md)| Force inclusion of banner fields | [optional] [default to 0]
 **include_theme** | [**BoolInt**](.md)| Force inclusion of theme fields | [optional] [default to 0]
 **include_fields** | **str**| Comma-separated whitelist of fields to return. With PMS API version 1.0.0 or later, this projection also applies to container attributes. Include size,totalSize,offset alongside item fields when paging, for example ratingKey,updatedAt,size,totalSize,offset. Otherwise the response may omit the pagination attributes needed to determine whether the complete result has been retrieved. This filters attributes on nested objects too. For example, Genre can contain an empty object, and Media can contain only Part with its size. Use excludeElements to omit the elements themselves. | [optional] 
 **exclude_fields** | **str**| Blacklist of fields to omit | [optional] 
 **async_augment_metadata** | [**BoolInt**](.md)| Async metadata augmentation | [optional] [default to 0]
 **async_refresh_local_media_agent** | [**BoolInt**](.md)| Async local media agent refresh | [optional] [default to 0]
 **nocache** | [**BoolInt**](.md)| Bypass cache | [optional] [default to 0]
 **skip_refresh** | [**BoolInt**](.md)| Skip synchronous refresh | [optional] [default to 0]
 **include_optional_elements** | **str**| Comma-separated list of optional elements to add to the response. Use &#x60;Stream&#x60; to request stream metadata within returned media parts. Unlike &#x60;includeElements&#x60;, this adds optional elements without excluding the normal response elements. | [optional] 
 **exclude_elements** | **str**| Comma-separated list of elements to exclude from the response | [optional] 
 **filters** | **str**| General filtering expression. | [optional] 
 **unwatched** | [**BoolInt**](.md)| Filter to unwatched only (1 &#x3D; true). | [optional] [default to 0]
 **genre** | **str**| Filter by genre. | [optional] 
 **studio** | **str**| Filter by studio. | [optional] 
 **content_rating** | **str**| Filter by content rating. | [optional] 
 **resolution** | **str**| Filter by resolution. | [optional] 
 **year** | **int**| Filter by year. | [optional] 
 **first_character** | **str**| Filter by first character of title. | [optional] 

### Return type

[**LibrarySectionListingResponse**](LibrarySectionListingResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A page of library items, with paging and library section information when available. |  * X-Plex-Container-Start - Offset of the first returned item when paginated. <br>  * X-Plex-Container-Total-Size -  <br>  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_moments**
> MediaContainerWithArtwork list_moments(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Set section moments

Get moments in a library section (typically for photos)

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_artwork import MediaContainerWithArtwork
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
    api_instance = openplexapi.ContentApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    section_id = 56 # int | Section identifier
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
        # Set section moments
        api_response = api_instance.list_moments(x_plex_client_identifier, section_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of ContentApi->list_moments:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ContentApi->list_moments: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **section_id** | **int**| Section identifier | 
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

[**MediaContainerWithArtwork**](MediaContainerWithArtwork.md)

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

