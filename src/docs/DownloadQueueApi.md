# openplexapi.DownloadQueueApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_download_queue_items**](DownloadQueueApi.md#add_download_queue_items) | **POST** /downloadQueue/{queueId}/add | Add to download queue
[**create_download_queue**](DownloadQueueApi.md#create_download_queue) | **POST** /downloadQueue | Create download queue
[**get_download_queue**](DownloadQueueApi.md#get_download_queue) | **GET** /downloadQueue/{queueId} | Get a download queue
[**get_download_queue_items**](DownloadQueueApi.md#get_download_queue_items) | **GET** /downloadQueue/{queueId}/items/{itemId} | Get download queue items
[**get_download_queue_media**](DownloadQueueApi.md#get_download_queue_media) | **GET** /downloadQueue/{queueId}/item/{itemId}/media | Grab download queue media
[**get_item_decision**](DownloadQueueApi.md#get_item_decision) | **GET** /downloadQueue/{queueId}/item/{itemId}/decision | Grab download queue item decision
[**list_download_queue_items**](DownloadQueueApi.md#list_download_queue_items) | **GET** /downloadQueue/{queueId}/items | Get download queue items
[**remove_download_queue_items**](DownloadQueueApi.md#remove_download_queue_items) | **DELETE** /downloadQueue/{queueId}/items/{itemId} | Delete download queue items
[**restart_processing_download_queue_items**](DownloadQueueApi.md#restart_processing_download_queue_items) | **POST** /downloadQueue/{queueId}/items/{itemId}/restart | Restart processing of items from the decision


# **add_download_queue_items**
> AddedItemsResponse add_download_queue_items(x_plex_client_identifier, queue_id, keys, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, advanced_subtitles=advanced_subtitles, audio_boost=audio_boost, audio_channel_count=audio_channel_count, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, video_bitrate=video_bitrate, video_quality=video_quality, video_resolution=video_resolution)

Add to download queue

Available: 0.2.0

Add items to the download queue
The audio enhancement flags and client-profile headers below are documented
by the [PMS API 1.2.5 reference](https://developer.plex.tv/pms/).

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.added_items_response import AddedItemsResponse
from openplexapi.models.bool_int import BoolInt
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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
    keys = ['[/library/metadata/3, /library/metadata/6]'] # List[str] | Keys to add
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    x_plex_client_profile_extra = 'add-limitation(scope=videoCodec&scopeName=*&type=upperBound&name=video.frameRate&value=60&replace=true)' # str | Client profile augmentations applied when deciding how to prepare the download. (optional)
    x_plex_client_profile_name = 'generic' # str | Built-in client profile used for the decision, normally generic when explicitly selected. (optional)
    advanced_subtitles = 'burn' # str | Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * 'burn' - Burn incompatible advanced text subtitles into the video stream * 'text' - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost (optional)
    audio_boost = 50 # int | Percentage of original audio loudness to use when transcoding (100 is equivalent to original volume, 50 is half, 200 is double, etc) (optional)
    audio_channel_count = 5 # int | Target video number of audio channels. (optional)
    normalize_loudness = 0 # BoolInt | Normalize audio loudness using the track's loudness analysis results. (optional) (default to 0)
    boost_dialog = 0 # BoolInt | Boost dialog in the audio track. (optional) (default to 0)
    auto_adjust_quality = 0 # BoolInt | Indicates the client supports ABR. (optional) (default to 0)
    auto_adjust_subtitle = 0 # BoolInt | Indicates if the server should adjust subtitles based on Voice Activity Data. (optional) (default to 0)
    direct_play = 0 # BoolInt | Indicates the client supports direct playing the indicated content. (optional) (default to 0)
    direct_stream = 0 # BoolInt | Indicates the client supports direct streaming the video of the indicated content. (optional) (default to 0)
    direct_stream_audio = 0 # BoolInt | Indicates the client supports direct streaming the audio of the indicated content. (optional) (default to 0)
    disable_resolution_rotation = 0 # BoolInt | Indicates if resolution should be adjusted for orientation. (optional) (default to 0)
    has_mde = 0 # BoolInt | Ignore client profiles when determining if direct play is possible. Only has an effect when directPlay=1 and both mediaIndex and partIndex are specified and neither are -1 (optional) (default to 0)
    location = 'location_example' # str | Network type of the client, can be used to help determine target bitrate. (optional)
    media_buffer_size = 102400 # int | Buffer size used in playback (in KB). Clients should specify a lower bound if not known exactly. This value could make the difference between transcoding and direct play on bandwidth constrained networks. (optional)
    media_index = 0 # int | Index of the media to transcode. -1 or not specified indicates let the server choose. (optional)
    music_bitrate = 5000 # int | Target bitrate for audio only files (in kbps, used to transcode). (optional)
    offset = 90.5 # float | Offset from the start of the media (in seconds). (optional)
    part_index = 0 # int | Index of the part to transcode. -1 or not specified indicates the server should join parts together in a transcode (optional)
    path = '/library/metadata/151671' # str | Internal PMS path of the media to transcode. (optional)
    peak_bitrate = 12000 # int | Maximum bitrate (in kbps) to use in ABR. (optional)
    photo_resolution = '1080x1080' # str | Target photo resolution. (optional)
    protocol = 'protocol_example' # str | Indicates the network streaming protocol to be used for the transcode session: * 'http' - include the file in the http response such as MKV streaming * 'hls' - hls stream (RFC 8216) * 'dash' - dash stream (ISO/IEC 23009-1:2022) (optional)
    seconds_per_segment = 5 # int | Number of seconds to include in each transcoded segment (optional)
    subtitle_size = 50 # int | Percentage of original subtitle size to use when burning subtitles (100 is equivalent to original size, 50 is half, ect) (optional)
    subtitles = 'subtitles_example' # str | Indicates how subtitles should be included: * 'auto' - Compute the appropriate subtitle setting automatically * 'burn' - Burn the selected subtitle; auto if no selected subtitle * 'none' - Ignore all subtitle streams * 'sidecar' - The selected subtitle should be provided as a sidecar * 'embedded' - The selected subtitle should be provided as an embedded stream * 'segmented' - The selected subtitle should be provided as a segmented stream (optional)
    video_bitrate = 12000 # int | Target video bitrate (in kbps). (optional)
    video_quality = 50 # int | Target video quality. (optional)
    video_resolution = '1080x1080' # str | Target maximum video resolution. (optional)

    try:
        # Add to download queue
        api_response = api_instance.add_download_queue_items(x_plex_client_identifier, queue_id, keys, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, advanced_subtitles=advanced_subtitles, audio_boost=audio_boost, audio_channel_count=audio_channel_count, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, video_bitrate=video_bitrate, video_quality=video_quality, video_resolution=video_resolution)
        print("The response of DownloadQueueApi->add_download_queue_items:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->add_download_queue_items: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
 **keys** | [**List[str]**](str.md)| Keys to add | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **x_plex_client_profile_extra** | **str**| Client profile augmentations applied when deciding how to prepare the download. | [optional] 
 **x_plex_client_profile_name** | **str**| Built-in client profile used for the decision, normally generic when explicitly selected. | [optional] 
 **advanced_subtitles** | **str**| Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * &#39;burn&#39; - Burn incompatible advanced text subtitles into the video stream * &#39;text&#39; - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost | [optional] 
 **audio_boost** | **int**| Percentage of original audio loudness to use when transcoding (100 is equivalent to original volume, 50 is half, 200 is double, etc) | [optional] 
 **audio_channel_count** | **int**| Target video number of audio channels. | [optional] 
 **normalize_loudness** | [**BoolInt**](.md)| Normalize audio loudness using the track&#39;s loudness analysis results. | [optional] [default to 0]
 **boost_dialog** | [**BoolInt**](.md)| Boost dialog in the audio track. | [optional] [default to 0]
 **auto_adjust_quality** | [**BoolInt**](.md)| Indicates the client supports ABR. | [optional] [default to 0]
 **auto_adjust_subtitle** | [**BoolInt**](.md)| Indicates if the server should adjust subtitles based on Voice Activity Data. | [optional] [default to 0]
 **direct_play** | [**BoolInt**](.md)| Indicates the client supports direct playing the indicated content. | [optional] [default to 0]
 **direct_stream** | [**BoolInt**](.md)| Indicates the client supports direct streaming the video of the indicated content. | [optional] [default to 0]
 **direct_stream_audio** | [**BoolInt**](.md)| Indicates the client supports direct streaming the audio of the indicated content. | [optional] [default to 0]
 **disable_resolution_rotation** | [**BoolInt**](.md)| Indicates if resolution should be adjusted for orientation. | [optional] [default to 0]
 **has_mde** | [**BoolInt**](.md)| Ignore client profiles when determining if direct play is possible. Only has an effect when directPlay&#x3D;1 and both mediaIndex and partIndex are specified and neither are -1 | [optional] [default to 0]
 **location** | **str**| Network type of the client, can be used to help determine target bitrate. | [optional] 
 **media_buffer_size** | **int**| Buffer size used in playback (in KB). Clients should specify a lower bound if not known exactly. This value could make the difference between transcoding and direct play on bandwidth constrained networks. | [optional] 
 **media_index** | **int**| Index of the media to transcode. -1 or not specified indicates let the server choose. | [optional] 
 **music_bitrate** | **int**| Target bitrate for audio only files (in kbps, used to transcode). | [optional] 
 **offset** | **float**| Offset from the start of the media (in seconds). | [optional] 
 **part_index** | **int**| Index of the part to transcode. -1 or not specified indicates the server should join parts together in a transcode | [optional] 
 **path** | **str**| Internal PMS path of the media to transcode. | [optional] 
 **peak_bitrate** | **int**| Maximum bitrate (in kbps) to use in ABR. | [optional] 
 **photo_resolution** | **str**| Target photo resolution. | [optional] 
 **protocol** | **str**| Indicates the network streaming protocol to be used for the transcode session: * &#39;http&#39; - include the file in the http response such as MKV streaming * &#39;hls&#39; - hls stream (RFC 8216) * &#39;dash&#39; - dash stream (ISO/IEC 23009-1:2022) | [optional] 
 **seconds_per_segment** | **int**| Number of seconds to include in each transcoded segment | [optional] 
 **subtitle_size** | **int**| Percentage of original subtitle size to use when burning subtitles (100 is equivalent to original size, 50 is half, ect) | [optional] 
 **subtitles** | **str**| Indicates how subtitles should be included: * &#39;auto&#39; - Compute the appropriate subtitle setting automatically * &#39;burn&#39; - Burn the selected subtitle; auto if no selected subtitle * &#39;none&#39; - Ignore all subtitle streams * &#39;sidecar&#39; - The selected subtitle should be provided as a sidecar * &#39;embedded&#39; - The selected subtitle should be provided as an embedded stream * &#39;segmented&#39; - The selected subtitle should be provided as a segmented stream | [optional] 
 **video_bitrate** | **int**| Target video bitrate (in kbps). | [optional] 
 **video_quality** | **int**| Target video quality. | [optional] 
 **video_resolution** | **str**| Target maximum video resolution. | [optional] 

### Return type

[**AddedItemsResponse**](AddedItemsResponse.md)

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

# **create_download_queue**
> DownloadQueuesResponse create_download_queue()

Create download queue

Available: 0.2.0

Creates a download queue for this client if one doesn't exist, or returns the existing queue for this client and user.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.download_queues_response import DownloadQueuesResponse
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
    api_instance = openplexapi.DownloadQueueApi(api_client)

    try:
        # Create download queue
        api_response = api_instance.create_download_queue()
        print("The response of DownloadQueueApi->create_download_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->create_download_queue: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**DownloadQueuesResponse**](DownloadQueuesResponse.md)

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

# **get_download_queue**
> DownloadQueuesResponse get_download_queue(x_plex_client_identifier, queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get a download queue

Available: 0.2.0

Get a download queue by its id

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.download_queues_response import DownloadQueuesResponse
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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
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
        # Get a download queue
        api_response = api_instance.get_download_queue(x_plex_client_identifier, queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of DownloadQueueApi->get_download_queue:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->get_download_queue: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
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

[**DownloadQueuesResponse**](DownloadQueuesResponse.md)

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

# **get_download_queue_items**
> DownloadItemsResponse get_download_queue_items(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get download queue items

Available: 0.2.0

Get items from a download queue

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.download_items_response import DownloadItemsResponse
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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
    item_id = [[32, 345, 23]] # List[int] | The item ids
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
        # Get download queue items
        api_response = api_instance.get_download_queue_items(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of DownloadQueueApi->get_download_queue_items:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->get_download_queue_items: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
 **item_id** | [**List[int]**](int.md)| The item ids | 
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

[**DownloadItemsResponse**](DownloadItemsResponse.md)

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

# **get_download_queue_media**
> bytes get_download_queue_media(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Grab download queue media

Available: 0.2.0

Grab the media for a download queue item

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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
    item_id = 32 # int | The item ids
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
        # Grab download queue media
        api_response = api_instance.get_download_queue_media(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of DownloadQueueApi->get_download_queue_media:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->get_download_queue_media: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
 **item_id** | **int**| The item ids | 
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

**bytes**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The raw media file |  -  |
**404** | No media was found for the requested queue and item IDs (observed on PMS 1.43.5.11079). |  -  |
**503** | The item is waiting for transcoding or is still transcoding. Check &#x60;Retry-After&#x60; for an estimate. |  * Retry-After - The estimated time before completion or -1 if unknown <br>  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_item_decision**
> MediaContainerWithDecision get_item_decision(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Grab download queue item decision

Available: 0.2.0

Grab the decision for a download queue item

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.media_container_with_decision import MediaContainerWithDecision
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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
    item_id = 32 # int | The item ids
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
        # Grab download queue item decision
        api_response = api_instance.get_item_decision(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of DownloadQueueApi->get_item_decision:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->get_item_decision: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
 **item_id** | **int**| The item ids | 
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

[**MediaContainerWithDecision**](MediaContainerWithDecision.md)

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The decision for this queue item, with result codes directly on the media container. |  -  |
**400** | The item is not in a state where a decision is available |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_download_queue_items**
> DownloadItemsResponse list_download_queue_items(x_plex_client_identifier, queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get download queue items

Available: 0.2.0

Get items from a download queue

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.download_items_response import DownloadItemsResponse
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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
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
        # Get download queue items
        api_response = api_instance.list_download_queue_items(x_plex_client_identifier, queue_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of DownloadQueueApi->list_download_queue_items:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->list_download_queue_items: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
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

[**DownloadItemsResponse**](DownloadItemsResponse.md)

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

# **remove_download_queue_items**
> remove_download_queue_items(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Delete download queue items

delete items from a download queue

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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
    item_id = [[32, 345, 23]] # List[int] | The item ids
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
        # Delete download queue items
        api_instance.remove_download_queue_items(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->remove_download_queue_items: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
 **item_id** | [**List[int]**](int.md)| The item ids | 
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
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **restart_processing_download_queue_items**
> restart_processing_download_queue_items(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Restart processing of items from the decision

Available: 0.2.0

Reprocess download queue items with previous decision parameters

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
    api_instance = openplexapi.DownloadQueueApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    queue_id = 56 # int | The queue id
    item_id = [[32, 345, 23]] # List[int] | The item ids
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
        # Restart processing of items from the decision
        api_instance.restart_processing_download_queue_items(x_plex_client_identifier, queue_id, item_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
    except Exception as e:
        print("Exception when calling DownloadQueueApi->restart_processing_download_queue_items: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **queue_id** | **int**| The queue id | 
 **item_id** | [**List[int]**](int.md)| The item ids | 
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
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

