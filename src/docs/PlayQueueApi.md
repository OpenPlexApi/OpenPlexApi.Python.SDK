# openplexapi.PlayQueueApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_to_play_queue**](PlayQueueApi.md#add_to_play_queue) | **PUT** /playQueues/{playQueueId} | Add a generator or playlist to a play queue
[**clear_play_queue**](PlayQueueApi.md#clear_play_queue) | **DELETE** /playQueues/{playQueueId}/items | Clear a play queue
[**create_play_queue**](PlayQueueApi.md#create_play_queue) | **POST** /playQueues | Create a play queue
[**delete_play_queue_item**](PlayQueueApi.md#delete_play_queue_item) | **DELETE** /playQueues/{playQueueId}/items/{playQueueItemId} | Delete an item from a play queue
[**get_play_queue**](PlayQueueApi.md#get_play_queue) | **GET** /playQueues/{playQueueId} | Retrieve a play queue
[**move_play_queue_item**](PlayQueueApi.md#move_play_queue_item) | **PUT** /playQueues/{playQueueId}/items/{playQueueItemId}/move | Move an item in a play queue
[**reset_play_queue**](PlayQueueApi.md#reset_play_queue) | **PUT** /playQueues/{playQueueId}/reset | Reset a play queue
[**shuffle**](PlayQueueApi.md#shuffle) | **PUT** /playQueues/{playQueueId}/shuffle | Shuffle a play queue
[**unshuffle**](PlayQueueApi.md#unshuffle) | **PUT** /playQueues/{playQueueId}/unshuffle | Unshuffle a play queue


# **add_to_play_queue**
> UpdatedPlayQueueResponse add_to_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, uri=uri, playlist_id=playlist_id, next=next)

Add a generator or playlist to a play queue

Adds an item to a play queue (e.g. party mode). Increments the version of the play queue. Takes the following parameters (`uri` and `playlistID` are mutually exclusive). Returns the modified play queue.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    uri = 'uri_example' # str | The content URI for what we're adding to the queue. (optional)
    playlist_id = 'playlist_id_example' # str | The ID of the playlist to add to the playQueue. (optional)
    next = 0 # BoolInt | Play this item next (defaults to 0 - queueing at the end of manually queued items). (optional) (default to 0)

    try:
        # Add a generator or playlist to a play queue
        api_response = api_instance.add_to_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, uri=uri, playlist_id=playlist_id, next=next)
        print("The response of PlayQueueApi->add_to_play_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->add_to_play_queue: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **uri** | **str**| The content URI for what we&#39;re adding to the queue. | [optional] 
 **playlist_id** | **str**| The ID of the playlist to add to the playQueue. | [optional] 
 **next** | [**BoolInt**](.md)| Play this item next (defaults to 0 - queueing at the end of manually queued items). | [optional] [default to 0]

### Return type

[**UpdatedPlayQueueResponse**](UpdatedPlayQueueResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated play queue, as documented in the Plex PMS reference. |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**404** | The play queue or requested playlist was not found, or the playlist is not accessible to the requesting account (Plex PMS changelog PM-6424). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **clear_play_queue**
> UpdatedPlayQueueResponse clear_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Clear a play queue

Clear items from a play queue. Do not assume the result is empty: an isolated
admin observation on PMS 1.43.4.10903 retained the selected occurrence while
advancing the queue version. Read the returned count and item window.
See [versioned queue evidence](https://github.com/mtdewwolf/sloplex/blob/9c8448412532fe3a248c9afee317772459038f05/docs/evidence/plex-1.43.4-queue-runtime.json).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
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
        # Clear a play queue
        api_response = api_instance.clear_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of PlayQueueApi->clear_play_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->clear_play_queue: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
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

[**UpdatedPlayQueueResponse**](UpdatedPlayQueueResponse.md)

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
**404** | Play queue not found or belongs to another account, unless requested by the server owner (PMS API 1.2.5, PM-6295). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_play_queue**
> UpdatedPlayQueueResponse create_play_queue(x_plex_client_identifier, type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, uri=uri, playlist_id=playlist_id, key=key, shuffle=shuffle, repeat=repeat, continuous=continuous, extras_prefix_count=extras_prefix_count, recursive=recursive, on_deck=on_deck, include_chapters=include_chapters, include_related=include_related)

Create a play queue

Makes a new play queue for a device. The source of the playqueue can either be a URI, or a playlist. The response is a media container with the initial items in the queue. Each item in the queue will be a regular item but with `playQueueItemID` - a unique ID since the queue could have repeated items with the same `ratingKey`.
Note: Either `uri` or `playlistID` must be specified

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    type = 'type_example' # str | The type of play queue to create
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    uri = 'uri_example' # str | The content URI for what we're playing. (optional)
    playlist_id = 56 # int | the ID of the playlist we're playing. (optional)
    key = 'key_example' # str | The key of the first item to play, defaults to the first in the play queue. (optional)
    shuffle = 0 # BoolInt | Whether to shuffle the playlist, defaults to 0. (optional) (default to 0)
    repeat = 0 # BoolInt | If the PQ is bigger than the window, fill any empty space with wraparound items, defaults to 0. (optional) (default to 0)
    continuous = 0 # BoolInt | Whether to create a continuous play queue (e.g. from an episode), defaults to 0. (optional) (default to 0)
    extras_prefix_count = 56 # int | Number of trailers to prepend a movie with not including the pre-roll. If omitted the pre-roll will not be returned in the play queue. When resuming a movie `extrasPrefixCount` should be omitted as a parameter instead of passing 0. (optional)
    recursive = 1 # int | Only applies to queues of type photo, whether to retrieve all descendent photos from an album or section, defaults to 1. (optional) (default to 1)
    on_deck = 0 # BoolInt | Only applies to queues of type show or seasons, whether to return a queue that is started on the On Deck episode if one exists. Otherwise begins the play queue on the beginning of the show or season. (optional) (default to 0)
    include_chapters = 56 # int | Chapter expansion selector sent by PlayQueue._createArgs in Python PlexAPI revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd; no server default or response presence guarantee is inferred. (optional)
    include_related = 56 # int | Related-item expansion selector sent by the same pinned queue consumer. (optional)

    try:
        # Create a play queue
        api_response = api_instance.create_play_queue(x_plex_client_identifier, type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, uri=uri, playlist_id=playlist_id, key=key, shuffle=shuffle, repeat=repeat, continuous=continuous, extras_prefix_count=extras_prefix_count, recursive=recursive, on_deck=on_deck, include_chapters=include_chapters, include_related=include_related)
        print("The response of PlayQueueApi->create_play_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->create_play_queue: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **type** | **str**| The type of play queue to create | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **uri** | **str**| The content URI for what we&#39;re playing. | [optional] 
 **playlist_id** | **int**| the ID of the playlist we&#39;re playing. | [optional] 
 **key** | **str**| The key of the first item to play, defaults to the first in the play queue. | [optional] 
 **shuffle** | [**BoolInt**](.md)| Whether to shuffle the playlist, defaults to 0. | [optional] [default to 0]
 **repeat** | [**BoolInt**](.md)| If the PQ is bigger than the window, fill any empty space with wraparound items, defaults to 0. | [optional] [default to 0]
 **continuous** | [**BoolInt**](.md)| Whether to create a continuous play queue (e.g. from an episode), defaults to 0. | [optional] [default to 0]
 **extras_prefix_count** | **int**| Number of trailers to prepend a movie with not including the pre-roll. If omitted the pre-roll will not be returned in the play queue. When resuming a movie &#x60;extrasPrefixCount&#x60; should be omitted as a parameter instead of passing 0. | [optional] 
 **recursive** | **int**| Only applies to queues of type photo, whether to retrieve all descendent photos from an album or section, defaults to 1. | [optional] [default to 1]
 **on_deck** | [**BoolInt**](.md)| Only applies to queues of type show or seasons, whether to return a queue that is started on the On Deck episode if one exists. Otherwise begins the play queue on the beginning of the show or season. | [optional] [default to 0]
 **include_chapters** | **int**| Chapter expansion selector sent by PlayQueue._createArgs in Python PlexAPI revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd; no server default or response presence guarantee is inferred. | [optional] 
 **include_related** | **int**| Related-item expansion selector sent by the same pinned queue consumer. | [optional] 

### Return type

[**UpdatedPlayQueueResponse**](UpdatedPlayQueueResponse.md)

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
**404** | The requested playlist was not found or is not accessible to the requesting account (Plex PMS changelog PM-6424). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_play_queue_item**
> UpdatedPlayQueueResponse delete_play_queue_item(x_plex_client_identifier, play_queue_id, play_queue_item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Delete an item from a play queue

Delete an item from a play queue and advance its version. The returned item
window can reflect the deletion while version, count or marker attributes
still reflect the prior state, as observed on isolated PMS 1.43.4.10903.
Do not treat every response attribute as an atomic post-mutation snapshot.
See [versioned queue-region evidence](https://github.com/mtdewwolf/sloplex/blob/9c8448412532fe3a248c9afee317772459038f05/docs/evidence/plex-1.43.4-queue-regions.json).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
    play_queue_item_id = 123 # int | The unique ID assigned to an item within this play queue. Unlike a media item's ratingKey, it distinguishes repeated occurrences of the same item.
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
        # Delete an item from a play queue
        api_response = api_instance.delete_play_queue_item(x_plex_client_identifier, play_queue_id, play_queue_item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of PlayQueueApi->delete_play_queue_item:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->delete_play_queue_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
 **play_queue_item_id** | **int**| The unique ID assigned to an item within this play queue. Unlike a media item&#39;s ratingKey, it distinguishes repeated occurrences of the same item. | 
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

[**UpdatedPlayQueueResponse**](UpdatedPlayQueueResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Queue response after removal; some attributes can retain pre-mutation values on the observed PMS version. |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**404** | The queue or item was not found, or the item belongs to a different queue (Plex PMS changelog PM-6295). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_play_queue**
> PlayQueueResponse get_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, own=own, owner=owner, center=center, window=window, include_before=include_before, include_after=include_after)

Retrieve a play queue

Retrieve the current item window, centered on the selected item by default. Only the owning account and the server owner can read a queue. PMS omits inaccessible items, so a window can contain fewer items than requested. See the [Plex PMS reference](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
from openplexapi.models.play_queue_response import PlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    own = 0 # BoolInt | Hand the queue to the requesting client or the client specified by `owner`, replacing that client's existing queue of the same account and type without changing the owning account. Without a client identifier, no handoff occurs. The background processing queue cannot be handed off. (optional) (default to 0)
    owner = 'owner_example' # str | With `own=1`, the receiving client's identifier. Defaults to the request's `X-Plex-Client-Identifier`. (optional)
    center = '123' # str | The item ID at the center of the window, without changing the selection. An item belonging to a different queue is treated as unknown. (optional)
    window = 5 # int | How many items on each side of the center of the window. In isolated PMS 1.43.4.10903 observations, window=0 returned no metadata items, not the center item alone. Read the returned window rather than assuming a fixed count. (optional)
    include_before = 1 # int | Whether to include the items before the center; if 0, the center is not included either. Defaults to 1. (optional) (default to 1)
    include_after = 1 # int | Whether to include the items after the center; if 0, the center is not included either. Defaults to 1. (optional) (default to 1)

    try:
        # Retrieve a play queue
        api_response = api_instance.get_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, own=own, owner=owner, center=center, window=window, include_before=include_before, include_after=include_after)
        print("The response of PlayQueueApi->get_play_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->get_play_queue: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **own** | [**BoolInt**](.md)| Hand the queue to the requesting client or the client specified by &#x60;owner&#x60;, replacing that client&#39;s existing queue of the same account and type without changing the owning account. Without a client identifier, no handoff occurs. The background processing queue cannot be handed off. | [optional] [default to 0]
 **owner** | **str**| With &#x60;own&#x3D;1&#x60;, the receiving client&#39;s identifier. Defaults to the request&#39;s &#x60;X-Plex-Client-Identifier&#x60;. | [optional] 
 **center** | **str**| The item ID at the center of the window, without changing the selection. An item belonging to a different queue is treated as unknown. | [optional] 
 **window** | **int**| How many items on each side of the center of the window. In isolated PMS 1.43.4.10903 observations, window&#x3D;0 returned no metadata items, not the center item alone. Read the returned window rather than assuming a fixed count. | [optional] 
 **include_before** | **int**| Whether to include the items before the center; if 0, the center is not included either. Defaults to 1. | [optional] [default to 1]
 **include_after** | **int**| Whether to include the items after the center; if 0, the center is not included either. Defaults to 1. | [optional] [default to 1]

### Return type

[**PlayQueueResponse**](PlayQueueResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The play queue |  -  |
**400** | Invalid request or attempted handoff of the background processing queue. |  -  |
**404** | The queue does not exist or is owned by another account and the caller is not the server owner. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **move_play_queue_item**
> UpdatedPlayQueueResponse move_play_queue_item(x_plex_client_identifier, play_queue_id, play_queue_item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, after=after)

Move an item in a play queue

Moves an item in a play queue, and increases the version of the play queue. Returns the modified play queue.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
    play_queue_item_id = 123 # int | The unique ID assigned to an item within this play queue. Unlike a media item's ratingKey, it distinguishes repeated occurrences of the same item.
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    after = 56 # int | The queue item after which to place the moved item. If omitted, move to the beginning. An item belonging to a different queue is treated as unknown. (optional)

    try:
        # Move an item in a play queue
        api_response = api_instance.move_play_queue_item(x_plex_client_identifier, play_queue_id, play_queue_item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, after=after)
        print("The response of PlayQueueApi->move_play_queue_item:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->move_play_queue_item: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
 **play_queue_item_id** | **int**| The unique ID assigned to an item within this play queue. Unlike a media item&#39;s ratingKey, it distinguishes repeated occurrences of the same item. | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **after** | **int**| The queue item after which to place the moved item. If omitted, move to the beginning. An item belonging to a different queue is treated as unknown. | [optional] 

### Return type

[**UpdatedPlayQueueResponse**](UpdatedPlayQueueResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The play queue after the item was moved. |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**404** | Play queue or queue item not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **reset_play_queue**
> SuccessResponse reset_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Reset a play queue

Reset a play queue to the first item being the current item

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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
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
        # Reset a play queue
        api_response = api_instance.reset_play_queue(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of PlayQueueApi->reset_play_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->reset_play_queue: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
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
**200** | Successfully updated reset a play queue |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**404** | Play queue not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **shuffle**
> UpdatedPlayQueueResponse shuffle(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Shuffle a play queue

Shuffle a play queue (or reshuffles if already shuffled). The currently selected item is maintained. Note that this is currently only supported for play queues *without* an Up Next area. Returns the modified play queue.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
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
        # Shuffle a play queue
        api_response = api_instance.shuffle(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of PlayQueueApi->shuffle:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->shuffle: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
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

[**UpdatedPlayQueueResponse**](UpdatedPlayQueueResponse.md)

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
**404** | Play queue not found or current item not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **unshuffle**
> UpdatedPlayQueueResponse unshuffle(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Unshuffle a play queue

Unshuffles a play queue and restores "natural order". Note that this is currently only supported for play queues *without* an Up Next area. Returns the modified play queue.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.updated_play_queue_response import UpdatedPlayQueueResponse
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
    api_instance = openplexapi.PlayQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    play_queue_id = 42 # int | The ID of the play queue.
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
        # Unshuffle a play queue
        api_response = api_instance.unshuffle(x_plex_client_identifier, play_queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of PlayQueueApi->unshuffle:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling PlayQueueApi->unshuffle: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **play_queue_id** | **int**| The ID of the play queue. | 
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

[**UpdatedPlayQueueResponse**](UpdatedPlayQueueResponse.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The play queue in natural order. |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**404** | Play queue not found or current item not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

