# openplexapi.TimelineApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_conversion_queue**](TimelineApi.md#get_conversion_queue) | **GET** /playQueues/1 | Get Conversion Queue
[**mark_played**](TimelineApi.md#mark_played) | **PUT** /:/scrobble | Mark an item as played
[**report**](TimelineApi.md#report) | **POST** /:/timeline | Report media timeline
[**unscrobble**](TimelineApi.md#unscrobble) | **PUT** /:/unscrobble | Mark an item as unplayed


# **get_conversion_queue**
> MediaContainerWithPlayQueue get_conversion_queue(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get Conversion Queue

Get the conversion/optimization queue.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_play_queue import MediaContainerWithPlayQueue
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
    api_instance = openplexapi.TimelineApi(api_client)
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
        # Get Conversion Queue
        api_response = api_instance.get_conversion_queue(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of TimelineApi->get_conversion_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimelineApi->get_conversion_queue: %s\n" % e)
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

[**MediaContainerWithPlayQueue**](MediaContainerWithPlayQueue.md)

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
**404** | The conversion queue was not found. Observed on PMS 1.43.6.11212. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **mark_played**
> mark_played(x_plex_client_identifier, identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, key=key, uri=uri)

Mark an item as played

Mark an item as played.  Note, this does not create any view history of this item but rather just sets the state as played. The client must provide either the `key` or `uri` query parameter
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
    api_instance = openplexapi.TimelineApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    identifier = 'identifier_example' # str | The identifier of the media provider containing the media to rate.  Typically `com.plexapp.plugins.library`
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    key = 'key_example' # str | The key of the item to rate.  This is the `ratingKey` found in metadata items (optional)
    uri = 'uri_example' # str | URI of the item to scrobble. Format is `library://<section-uuid>/item/<url-encoded-key>` or `plex://movie/<guid>` or `plex://episode/<guid>`. (optional)

    try:
        # Mark an item as played
        api_instance.mark_played(x_plex_client_identifier, identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, key=key, uri=uri)
    except Exception as e:
        print("Exception when calling TimelineApi->mark_played: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **identifier** | **str**| The identifier of the media provider containing the media to rate.  Typically &#x60;com.plexapp.plugins.library&#x60; | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **key** | **str**| The key of the item to rate.  This is the &#x60;ratingKey&#x60; found in metadata items | [optional] 
 **uri** | **str**| URI of the item to scrobble. Format is &#x60;library://&lt;section-uuid&gt;/item/&lt;url-encoded-key&gt;&#x60; or &#x60;plex://movie/&lt;guid&gt;&#x60; or &#x60;plex://episode/&lt;guid&gt;&#x60;. | [optional] 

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
**400** | Bad Request.  Can occur when parameters are of the wrong type, or missing |  -  |
**404** | Indicates that no library with the provide identifier can be found or no item can be found with the rating key |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **report**
> TimelineReportResponse report(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, key=key, rating_key=rating_key, state=state, play_queue_item_id=play_queue_item_id, time=time, duration=duration, continuing=continuing, updated=updated, offline=offline, time_to_first_frame=time_to_first_frame, time_stalled=time_stalled, bandwidth=bandwidth, buffered_time=buffered_time, buffered_size=buffered_size, container_key=container_key, guid=guid, play_queue_id=play_queue_id, url=url, x_plex_session_identifier=x_plex_session_identifier)

Report media timeline

This endpoint is hit during media playback for an item. It must be hit whenever the play state changes, or in the absence of a play state change, in a regular fashion (generally this means every 10 seconds on a LAN/WAN, and every 20 seconds over cellular).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
from openplexapi.models.timeline_report_response import TimelineReportResponse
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
    api_instance = openplexapi.TimelineApi(api_client)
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
    key = '/foo' # str | The details key for the item. (optional)
    rating_key = 'xyz' # str | The rating key attribute for the item. (optional)
    state = 'playing' # str | The current state of the media. (optional)
    play_queue_item_id = '123' # str | If playing media from a play queue, the play queue's ID. (optional)
    time = 0 # int | The current time offset of playback in ms. (optional)
    duration = 10000 # int | The total duration of the item in ms. (optional)
    continuing = 0 # BoolInt | When state is `stopped`, a flag indicating whether or not the client is going to continue playing anothe item. (optional) (default to 0)
    updated = 14200000 # int | Used when a sync client comes online and is syncing media timelines, holds the time at which the playback state was last updated. (optional)
    offline = 0 # BoolInt | Also used by sync clients, used to indicate that a timeline is being synced from being offline, as opposed to being \"live\". (optional) (default to 0)
    time_to_first_frame = 1000 # int | Time in seconds till first frame is displayed.  Sent only on the first playing timeline request. (optional)
    time_stalled = 1000 # int | Time in seconds spent buffering since last request. (optional)
    bandwidth = 100 # int | Bandwidth in kbps as estimated by the client. (optional)
    buffered_time = 100 # int | Amount of time in seconds buffered by client.  Omit if computed by `bufferedSize` below. (optional)
    buffered_size = 1024 # int | Size in kilobytes of data buffered by client.  Omit if computed by `bufferedTime` above (optional)
    container_key = 'container_key_example' # str | Groups timeline reports (e.g. /playQueues/123). (optional)
    guid = 'guid_example' # str | Global unique identifier for the item. (optional)
    play_queue_id = 56 # int | Identifies the play queue itself (distinct from playQueueItemID). (optional)
    url = 'url_example' # str | Alternative to key/ratingKey (legacy). (optional)
    x_plex_session_identifier = 'x_plex_session_identifier_example' # str | Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) (optional)

    try:
        # Report media timeline
        api_response = api_instance.report(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, key=key, rating_key=rating_key, state=state, play_queue_item_id=play_queue_item_id, time=time, duration=duration, continuing=continuing, updated=updated, offline=offline, time_to_first_frame=time_to_first_frame, time_stalled=time_stalled, bandwidth=bandwidth, buffered_time=buffered_time, buffered_size=buffered_size, container_key=container_key, guid=guid, play_queue_id=play_queue_id, url=url, x_plex_session_identifier=x_plex_session_identifier)
        print("The response of TimelineApi->report:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TimelineApi->report: %s\n" % e)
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
 **key** | **str**| The details key for the item. | [optional] 
 **rating_key** | **str**| The rating key attribute for the item. | [optional] 
 **state** | **str**| The current state of the media. | [optional] 
 **play_queue_item_id** | **str**| If playing media from a play queue, the play queue&#39;s ID. | [optional] 
 **time** | **int**| The current time offset of playback in ms. | [optional] 
 **duration** | **int**| The total duration of the item in ms. | [optional] 
 **continuing** | [**BoolInt**](.md)| When state is &#x60;stopped&#x60;, a flag indicating whether or not the client is going to continue playing anothe item. | [optional] [default to 0]
 **updated** | **int**| Used when a sync client comes online and is syncing media timelines, holds the time at which the playback state was last updated. | [optional] 
 **offline** | [**BoolInt**](.md)| Also used by sync clients, used to indicate that a timeline is being synced from being offline, as opposed to being \&quot;live\&quot;. | [optional] [default to 0]
 **time_to_first_frame** | **int**| Time in seconds till first frame is displayed.  Sent only on the first playing timeline request. | [optional] 
 **time_stalled** | **int**| Time in seconds spent buffering since last request. | [optional] 
 **bandwidth** | **int**| Bandwidth in kbps as estimated by the client. | [optional] 
 **buffered_time** | **int**| Amount of time in seconds buffered by client.  Omit if computed by &#x60;bufferedSize&#x60; below. | [optional] 
 **buffered_size** | **int**| Size in kilobytes of data buffered by client.  Omit if computed by &#x60;bufferedTime&#x60; above | [optional] 
 **container_key** | **str**| Groups timeline reports (e.g. /playQueues/123). | [optional] 
 **guid** | **str**| Global unique identifier for the item. | [optional] 
 **play_queue_id** | **int**| Identifies the play queue itself (distinct from playQueueItemID). | [optional] 
 **url** | **str**| Alternative to key/ratingKey (legacy). | [optional] 
 **x_plex_session_identifier** | **str**| Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) | [optional] 

### Return type

[**TimelineReportResponse**](TimelineReportResponse.md)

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

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unscrobble**
> unscrobble(x_plex_client_identifier, identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, key=key, uri=uri)

Mark an item as unplayed

Mark an item as unplayed. The client must provide either the `key` or `uri` query parameter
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
    api_instance = openplexapi.TimelineApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    identifier = 'identifier_example' # str | The identifier of the media provider containing the media to rate.  Typically `com.plexapp.plugins.library`
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    key = 'key_example' # str | The key of the item to rate.  This is the `ratingKey` found in metadata items (optional)
    uri = 'uri_example' # str | URI of the item to scrobble. Format is `library://<section-uuid>/item/<url-encoded-key>` or `plex://movie/<guid>` or `plex://episode/<guid>`. (optional)

    try:
        # Mark an item as unplayed
        api_instance.unscrobble(x_plex_client_identifier, identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, key=key, uri=uri)
    except Exception as e:
        print("Exception when calling TimelineApi->unscrobble: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **identifier** | **str**| The identifier of the media provider containing the media to rate.  Typically &#x60;com.plexapp.plugins.library&#x60; | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **key** | **str**| The key of the item to rate.  This is the &#x60;ratingKey&#x60; found in metadata items | [optional] 
 **uri** | **str**| URI of the item to scrobble. Format is &#x60;library://&lt;section-uuid&gt;/item/&lt;url-encoded-key&gt;&#x60; or &#x60;plex://movie/&lt;guid&gt;&#x60; or &#x60;plex://episode/&lt;guid&gt;&#x60;. | [optional] 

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
**400** | Bad Request.  Can occur when parameters are of the wrong type, or missing |  -  |
**404** | Indicates that no library with the provide identifier can be found or no item can be found with the rating key |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

