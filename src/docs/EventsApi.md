# openplexapi.EventsApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**connect_web_socket**](EventsApi.md#connect_web_socket) | **GET** /:/websocket/notifications | Connect to WebSocket
[**get_notifications**](EventsApi.md#get_notifications) | **GET** /:/eventsource/notifications | Connect to Eventsource
[**get_websocket_notifications**](EventsApi.md#get_websocket_notifications) | **GET** /:/websockets/notifications | Get WebSocket Notifications


# **connect_web_socket**
> connect_web_socket(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, filter=filter)

Connect to WebSocket

Open a WebSocket connection for real-time notifications. After the HTTP upgrade, notifications arrive as WebSocket messages, not as an HTTP response body.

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
    api_instance = openplexapi.EventsApi(api_client)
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
    filter = ['filter_example'] # List[str] | By default, all events except logs are sent. A rich filtering mechanism is provided to allow clients to opt into or out of each event type using the `filters` parameter. For example:  - `filters=-log`: All event types except logs (the default). - `filters=foo,bar`: Only the foo and bar event types. - `filters=`: All events types. - `filters=-foo,bar`: All event types except foo and bar. (optional)

    try:
        # Connect to WebSocket
        api_instance.connect_web_socket(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, filter=filter)
    except Exception as e:
        print("Exception when calling EventsApi->connect_web_socket: %s\n" % e)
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
 **filter** | [**List[str]**](str.md)| By default, all events except logs are sent. A rich filtering mechanism is provided to allow clients to opt into or out of each event type using the &#x60;filters&#x60; parameter. For example:  - &#x60;filters&#x3D;-log&#x60;: All event types except logs (the default). - &#x60;filters&#x3D;foo,bar&#x60;: Only the foo and bar event types. - &#x60;filters&#x3D;&#x60;: All events types. - &#x60;filters&#x3D;-foo,bar&#x60;: All event types except foo and bar. | [optional] 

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
**101** | Switching Protocols - WebSocket connection established. |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |
**404** | This path may be unavailable on some PMS versions or deployments. The plural path &#x60;/:/websockets/notifications&#x60; is documented separately. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_notifications**
> bytes get_notifications(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, filter=filter)

Connect to Eventsource

Connect to the event source to get a stream of events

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
    api_instance = openplexapi.EventsApi(api_client)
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
    filter = ['filter_example'] # List[str] | By default, all events except logs are sent. A rich filtering mechanism is provided to allow clients to opt into or out of each event type using the `filters` parameter. For example:  - `filters=-log`: All event types except logs (the default). - `filters=foo,bar`: Only the foo and bar event types. - `filters=`: All events types. - `filters=-foo,bar`: All event types except foo and bar. (optional)

    try:
        # Connect to Eventsource
        api_response = api_instance.get_notifications(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, filter=filter)
        print("The response of EventsApi->get_notifications:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EventsApi->get_notifications: %s\n" % e)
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
 **filter** | [**List[str]**](str.md)| By default, all events except logs are sent. A rich filtering mechanism is provided to allow clients to opt into or out of each event type using the &#x60;filters&#x60; parameter. For example:  - &#x60;filters&#x3D;-log&#x60;: All event types except logs (the default). - &#x60;filters&#x3D;foo,bar&#x60;: Only the foo and bar event types. - &#x60;filters&#x3D;&#x60;: All events types. - &#x60;filters&#x3D;-foo,bar&#x60;: All event types except foo and bar. | [optional] 

### Return type

**bytes**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/event-stream, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_websocket_notifications**
> get_websocket_notifications(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get WebSocket Notifications

WebSocket endpoint for real-time notifications (plural alias). Connect with the X-Plex-Token header. After the HTTP upgrade, NotificationContainer messages arrive over the WebSocket, not as an HTTP response body.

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
    api_instance = openplexapi.EventsApi(api_client)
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

    try:
        # Get WebSocket Notifications
        api_instance.get_websocket_notifications(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
    except Exception as e:
        print("Exception when calling EventsApi->get_websocket_notifications: %s\n" % e)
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
**101** | Switching Protocols - WebSocket connection established |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

