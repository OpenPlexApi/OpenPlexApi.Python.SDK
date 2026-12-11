# openplexapi.StatusApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**delete_history**](StatusApi.md#delete_history) | **DELETE** /status/sessions/history/{historyId} | Delete Single History Item
[**get_background_tasks**](StatusApi.md#get_background_tasks) | **GET** /status/sessions/background | Get background tasks
[**get_history_item**](StatusApi.md#get_history_item) | **GET** /status/sessions/history/{historyId} | Get Single History Item
[**list_playback_history**](StatusApi.md#list_playback_history) | **GET** /status/sessions/history/all | List Playback History
[**list_sessions**](StatusApi.md#list_sessions) | **GET** /status/sessions | List Sessions
[**terminate_session**](StatusApi.md#terminate_session) | **POST** /status/sessions/terminate | Terminate a session


# **delete_history**
> StopAllRefreshes200Response delete_history(x_plex_client_identifier, history_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Delete Single History Item

Delete a single history item by id

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.stop_all_refreshes200_response import StopAllRefreshes200Response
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
    api_instance = openplexapi.StatusApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    history_id = 56 # int | The id of the history item (the `historyKey` from above)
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
        # Delete Single History Item
        api_response = api_instance.delete_history(x_plex_client_identifier, history_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of StatusApi->delete_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->delete_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **history_id** | **int**| The id of the history item (the &#x60;historyKey&#x60; from above) | 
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

[**StopAllRefreshes200Response**](StopAllRefreshes200Response.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * X-Plex-Container-Start - Offset of the first returned item when paginated. <br>  * X-Plex-Container-Total-Size - Total size of the result set when reported. <br>  |
**404** | History item not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_background_tasks**
> BackgroundTasksResponse get_background_tasks()

Get background tasks

Get the list of all background tasks

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.background_tasks_response import BackgroundTasksResponse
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
    api_instance = openplexapi.StatusApi(api_client)

    try:
        # Get background tasks
        api_response = api_instance.get_background_tasks()
        print("The response of StatusApi->get_background_tasks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->get_background_tasks: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**BackgroundTasksResponse**](BackgroundTasksResponse.md)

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

# **get_history_item**
> PlaybackHistoryMetadata get_history_item(x_plex_client_identifier, history_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get Single History Item

Get a single history item by id

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.playback_history_metadata import PlaybackHistoryMetadata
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
    api_instance = openplexapi.StatusApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    history_id = 56 # int | The id of the history item (the `historyKey` from above)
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
        # Get Single History Item
        api_response = api_instance.get_history_item(x_plex_client_identifier, history_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of StatusApi->get_history_item:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->get_history_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **history_id** | **int**| The id of the history item (the &#x60;historyKey&#x60; from above) | 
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

[**PlaybackHistoryMetadata**](PlaybackHistoryMetadata.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requested playback history record. |  * X-Plex-Container-Start - Offset of the first returned item when paginated. <br>  * X-Plex-Container-Total-Size -  <br>  |
**404** | History item not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_playback_history**
> PlaybackHistoryResponse list_playback_history(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_container_start=x_plex_container_start, x_plex_container_size=x_plex_container_size, account_id=account_id, viewed_at=viewed_at, library_section_id=library_section_id, metadata_item_id=metadata_item_id, sort=sort, exclude_elements=exclude_elements, exclude_fields=exclude_fields, include_fields=include_fields, include_elements=include_elements, viewed_at2=viewed_at2, viewed_at3=viewed_at3, device_id=device_id)

List Playback History

List all playback history (Admin can see all users, others can only see their own).
Pagination should be used on this endpoint.  Additionally this endpoint supports `includeFields`, `excludeFields`, `includeElements`, and `excludeElements` parameters.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.playback_history_response import PlaybackHistoryResponse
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
    api_instance = openplexapi.StatusApi(api_client)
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
    x_plex_container_start = 56 # int | Pagination start offset (optional)
    x_plex_container_size = 56 # int | Pagination page size (optional)
    account_id = 56 # int | The account id to restrict view history (optional)
    viewed_at = 56 # int | The time period to restrict history (typically of the form `viewedAt>=12456789`) (optional)
    library_section_id = 56 # int | The library section id to restrict view history (optional)
    metadata_item_id = 56 # int | The metadata item to restrict view history (can provide the id for a show to see all of that show's view history).  Note this is translated to `metadata_items.id`, `parents.id`, or `grandparents.id` internally depending on the metadata type. (optional)
    sort = ['[\"viewedAt:desc\",\"accountID\"]'] # List[str] | The field on which to sort.  Multiple orderings can be specified separated by `,` and the direction specified following a `:` (`desc` or `asc`; `asc` is assumed if not provided).  Note `metadataItemID` may not be used here. (optional)
    exclude_elements = 'exclude_elements_example' # str | Comma-separated list of elements to exclude from the response (optional)
    exclude_fields = 'exclude_fields_example' # str | Comma-separated list of fields to exclude from the response (optional)
    include_fields = 'include_fields_example' # str | Whitelist of fields to return (optional)
    include_elements = 'include_elements_example' # str | Whitelist of elements to include (optional)
    viewed_at2 = 56 # int | Greater-than filter for viewedAt timestamp (optional)
    viewed_at3 = 56 # int | Less-than filter for viewedAt timestamp (optional)
    device_id = 56 # int | Filter by device ID (optional)

    try:
        # List Playback History
        api_response = api_instance.list_playback_history(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_container_start=x_plex_container_start, x_plex_container_size=x_plex_container_size, account_id=account_id, viewed_at=viewed_at, library_section_id=library_section_id, metadata_item_id=metadata_item_id, sort=sort, exclude_elements=exclude_elements, exclude_fields=exclude_fields, include_fields=include_fields, include_elements=include_elements, viewed_at2=viewed_at2, viewed_at3=viewed_at3, device_id=device_id)
        print("The response of StatusApi->list_playback_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->list_playback_history: %s\n" % e)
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
 **x_plex_container_start** | **int**| Pagination start offset | [optional] 
 **x_plex_container_size** | **int**| Pagination page size | [optional] 
 **account_id** | **int**| The account id to restrict view history | [optional] 
 **viewed_at** | **int**| The time period to restrict history (typically of the form &#x60;viewedAt&gt;&#x3D;12456789&#x60;) | [optional] 
 **library_section_id** | **int**| The library section id to restrict view history | [optional] 
 **metadata_item_id** | **int**| The metadata item to restrict view history (can provide the id for a show to see all of that show&#39;s view history).  Note this is translated to &#x60;metadata_items.id&#x60;, &#x60;parents.id&#x60;, or &#x60;grandparents.id&#x60; internally depending on the metadata type. | [optional] 
 **sort** | [**List[str]**](str.md)| The field on which to sort.  Multiple orderings can be specified separated by &#x60;,&#x60; and the direction specified following a &#x60;:&#x60; (&#x60;desc&#x60; or &#x60;asc&#x60;; &#x60;asc&#x60; is assumed if not provided).  Note &#x60;metadataItemID&#x60; may not be used here. | [optional] 
 **exclude_elements** | **str**| Comma-separated list of elements to exclude from the response | [optional] 
 **exclude_fields** | **str**| Comma-separated list of fields to exclude from the response | [optional] 
 **include_fields** | **str**| Whitelist of fields to return | [optional] 
 **include_elements** | **str**| Whitelist of elements to include | [optional] 
 **viewed_at2** | **int**| Greater-than filter for viewedAt timestamp | [optional] 
 **viewed_at3** | **int**| Less-than filter for viewedAt timestamp | [optional] 
 **device_id** | **int**| Filter by device ID | [optional] 

### Return type

[**PlaybackHistoryResponse**](PlaybackHistoryResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * X-Plex-Container-Start - Offset of the first returned item when paginated. <br>  * X-Plex-Container-Total-Size - Total size of the result set when reported. <br>  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_sessions**
> ActivePlaybackSessionResponse list_sessions()

List Sessions

List all current playbacks on this server

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.active_playback_session_response import ActivePlaybackSessionResponse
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
    api_instance = openplexapi.StatusApi(api_client)

    try:
        # List Sessions
        api_response = api_instance.list_sessions()
        print("The response of StatusApi->list_sessions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling StatusApi->list_sessions: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**ActivePlaybackSessionResponse**](ActivePlaybackSessionResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  * X-Plex-Container-Start - Offset of the first returned item when paginated. <br>  * X-Plex-Container-Total-Size - Total size of the result set when reported. <br>  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **terminate_session**
> terminate_session(x_plex_client_identifier, session_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, reason=reason)

Terminate a session

Terminate a playback session kicking off the user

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
    api_instance = openplexapi.StatusApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    session_id = 'cdefghijklmnopqrstuvwxyz' # str | The session id (found in the `Session` element in [/status/sessions](#tag/Status/operation/statusGetSlash))
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    reason = 'Stop Playing' # str | The reason to give to the user (typically displayed in the client) (optional)

    try:
        # Terminate a session
        api_instance.terminate_session(x_plex_client_identifier, session_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, reason=reason)
    except Exception as e:
        print("Exception when calling StatusApi->terminate_session: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **session_id** | **str**| The session id (found in the &#x60;Session&#x60; element in [/status/sessions](#tag/Status/operation/statusGetSlash)) | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **reason** | **str**| The reason to give to the user (typically displayed in the client) | [optional] 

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
**401** | Server does not have the feature enabled |  -  |
**403** | sessionId is empty |  -  |
**404** | Session not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

