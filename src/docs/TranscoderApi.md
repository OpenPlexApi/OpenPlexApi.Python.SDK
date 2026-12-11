# openplexapi.TranscoderApi

All URIs are relative to *https://1-2-3-4.0123456789abcdef0123456789abcdef.plex.direct:32400*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_dash_segment**](TranscoderApi.md#get_dash_segment) | **GET** /{transcodeType}/:/transcode/universal/session/{sessionId}/{segmentId}.m4s | Get DASH Segment
[**get_hls_segment**](TranscoderApi.md#get_hls_segment) | **GET** /{transcodeType}/:/transcode/universal/session/{sessionId}/{segmentId}.ts | Get HLS Segment
[**get_transcode_sessions**](TranscoderApi.md#get_transcode_sessions) | **GET** /transcode/sessions | Get Transcode Sessions
[**make_decision**](TranscoderApi.md#make_decision) | **GET** /{transcodeType}/:/transcode/universal/decision | Make a decision on media playback
[**start_transcode_session**](TranscoderApi.md#start_transcode_session) | **GET** /{transcodeType}/:/transcode/universal/start.{extension} | Start A Transcoding Session
[**transcode_image**](TranscoderApi.md#transcode_image) | **GET** /photo/:/transcode | Transcode an image
[**transcode_music**](TranscoderApi.md#transcode_music) | **GET** /music/:/transcode | Transcode Music
[**transcode_subtitles**](TranscoderApi.md#transcode_subtitles) | **GET** /{transcodeType}/:/transcode/universal/subtitles | Transcode subtitles
[**trigger_fallback**](TranscoderApi.md#trigger_fallback) | **POST** /{transcodeType}/:/transcode/universal/fallback | Manually trigger a transcoder fallback


# **get_dash_segment**
> bytes get_dash_segment(x_plex_client_identifier, transcode_type, session_id, segment_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get DASH Segment

DASH segment delivery for adaptive streaming.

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
    api_instance = openplexapi.TranscoderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    transcode_type = 'transcode_type_example' # str | The type of transcoding (e.g., video, audio)
    session_id = 'session_id_example' # str | The unique identifier of the session
    segment_id = 'segment_id_example' # str | The unique identifier of the media segment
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
        # Get DASH Segment
        api_response = api_instance.get_dash_segment(x_plex_client_identifier, transcode_type, session_id, segment_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of TranscoderApi->get_dash_segment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->get_dash_segment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **transcode_type** | **str**| The type of transcoding (e.g., video, audio) | 
 **session_id** | **str**| The unique identifier of the session | 
 **segment_id** | **str**| The unique identifier of the media segment | 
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
 - **Accept**: video/mp4, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_hls_segment**
> bytes get_hls_segment(x_plex_client_identifier, transcode_type, session_id, segment_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Get HLS Segment

HLS TS segment delivery for adaptive streaming.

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
    api_instance = openplexapi.TranscoderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    transcode_type = 'transcode_type_example' # str | The type of transcoding (e.g., video, audio)
    session_id = 'session_id_example' # str | The unique identifier of the session
    segment_id = 'segment_id_example' # str | The unique identifier of the media segment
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
        # Get HLS Segment
        api_response = api_instance.get_hls_segment(x_plex_client_identifier, transcode_type, session_id, segment_id, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of TranscoderApi->get_hls_segment:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->get_hls_segment: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **transcode_type** | **str**| The type of transcoding (e.g., video, audio) | 
 **session_id** | **str**| The unique identifier of the session | 
 **segment_id** | **str**| The unique identifier of the media segment | 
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
 - **Accept**: video/mp2t, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_transcode_sessions**
> MediaContainerWithMetadata get_transcode_sessions()

Get Transcode Sessions

Get active transcode sessions.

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
    api_instance = openplexapi.TranscoderApi(api_client)

    try:
        # Get Transcode Sessions
        api_response = api_instance.get_transcode_sessions()
        print("The response of TranscoderApi->get_transcode_sessions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->get_transcode_sessions: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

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

# **make_decision**
> MediaContainerWithDecision make_decision(x_plex_client_identifier, transcode_type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id, advanced_subtitles=advanced_subtitles, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, platform=platform, audio_boost=audio_boost, audio_channel_count=audio_channel_count, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, max_video_bitrate=max_video_bitrate, video_resolution=video_resolution, copyts=copyts, video_bitrate=video_bitrate, video_quality=video_quality, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, x_plex_session_identifier=x_plex_session_identifier)

Make a decision on media playback

Make a decision on media playback based on client profile, and requested settings such as bandwidth and resolution.

### Example

* Api Key Authentication (token):

```python
import openplexapi
from openplexapi.models.bool_int import BoolInt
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
    api_instance = openplexapi.TranscoderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    transcode_type = 'transcode_type_example' # str | Type of transcode media
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    transcode_session_id = 'transcode_session_id_example' # str | Transcode session UUID (optional)
    advanced_subtitles = 'burn' # str | Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * 'burn' - Burn incompatible advanced text subtitles into the video stream * 'text' - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost (optional)
    normalize_loudness = 0 # BoolInt | Normalize audio loudness using analysis results (PMS API 1.2.5). (optional) (default to 0)
    boost_dialog = 0 # BoolInt | Boost dialog in the audio track (PMS API 1.2.5). (optional) (default to 0)
    platform = 'platform_example' # str | Client platform (some clients send this in addition to headers). (optional)
    audio_boost = 50 # int | Percentage of original audio loudness to use when transcoding (100 is equivalent to original volume, 50 is half, 200 is double, etc) (optional)
    audio_channel_count = 5 # int | Target video number of audio channels. (optional)
    auto_adjust_quality = 0 # BoolInt | Indicates the client supports ABR. (optional) (default to 0)
    auto_adjust_subtitle = 0 # BoolInt | Indicates if the server should adjust subtitles based on Voice Activity Data. (optional) (default to 0)
    direct_play = 0 # BoolInt | Indicates the client supports direct playing the indicated content. (optional) (default to 0)
    direct_stream = 0 # BoolInt | Indicates the client supports direct streaming the video of the indicated content. (optional) (default to 0)
    direct_stream_audio = 0 # BoolInt | Indicates the client supports direct streaming the audio of the indicated content. (optional) (default to 0)
    disable_resolution_rotation = 0 # BoolInt | Indicates if resolution should be adjusted for orientation. (optional) (default to 0)
    has_mde = 0 # BoolInt | Ignore client profiles when determining if direct play is possible. Only has an effect when directPlay=1 and both mediaIndex and partIndex are specified and neither are -1 (optional) (default to 0)
    location = 'wan' # str | Network type of the client, can be used to help determine target bitrate. (optional)
    media_buffer_size = 102400 # int | Buffer size used in playback (in KB). Clients should specify a lower bound if not known exactly. This value could make the difference between transcoding and direct play on bandwidth constrained networks. (optional)
    media_index = 0 # int | Index of the media to transcode. -1 or not specified indicates let the server choose. (optional)
    music_bitrate = 5000 # int | Target bitrate for audio only files (in kbps, used to transcode). (optional)
    offset = 90.5 # float | Offset from the start of the media (in seconds). (optional)
    part_index = 0 # int | Index of the part to transcode. -1 or not specified indicates the server should join parts together in a transcode (optional)
    path = '/library/metadata/151671' # str | Internal PMS path of the media to transcode. (optional)
    peak_bitrate = 12000 # int | Maximum bitrate (in kbps) to use in ABR. (optional)
    photo_resolution = '1080x1080' # str | Target photo resolution. (optional)
    protocol = 'dash' # str | Indicates the network streaming protocol to be used for the transcode session: * 'http' - include the file in the http response such as MKV streaming * 'hls' - hls stream (RFC 8216) * 'dash' - dash stream (ISO/IEC 23009-1:2022) (optional)
    seconds_per_segment = 5 # int | Number of seconds to include in each transcoded segment (optional)
    subtitle_size = 50 # int | Percentage of original subtitle size to use when burning subtitles (100 is equivalent to original size, 50 is half, ect) (optional)
    subtitles = 'burn' # str | Indicates how subtitles should be included: * 'auto' - Compute the appropriate subtitle setting automatically * 'burn' - Burn the selected subtitle; auto if no selected subtitle * 'none' - Ignore all subtitle streams * 'sidecar' - The selected subtitle should be provided as a sidecar * 'embedded' - The selected subtitle should be provided as an embedded stream * 'segmented' - The selected subtitle should be provided as a segmented stream (optional)
    max_video_bitrate = 56 # int | Client-side maximum video bitrate cap in kbps (optional)
    video_resolution = 'video_resolution_example' # str | Cap resolution string (e.g. 1920x1080) (optional)
    copyts = 0 # BoolInt | Copy timestamps instead of re-encoding them (optional) (default to 0)
    video_bitrate = 12000 # int | Target video bitrate (in kbps). (optional)
    video_quality = 50 # int | Target video quality. (optional)
    x_plex_client_profile_extra = 'add-limitation(scope=videoCodec&scopeName=*&type=upperBound&name=video.frameRate&value=60&replace=true)+append-transcode-target-codec(type=videoProfile&context=streaming&videoCodec=h264%2Chevc&audioCodec=aac&protocol=dash)' # str | See [Profile Augmentations](#section/API-Info/Profile-Augmentations) . (optional)
    x_plex_client_profile_name = 'generic' # str | Which built in Client Profile to use in the decision. Generally should only be used to specify the Generic profile. (optional)
    x_plex_session_identifier = 'x_plex_session_identifier_example' # str | Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) (optional)

    try:
        # Make a decision on media playback
        api_response = api_instance.make_decision(x_plex_client_identifier, transcode_type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id, advanced_subtitles=advanced_subtitles, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, platform=platform, audio_boost=audio_boost, audio_channel_count=audio_channel_count, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, max_video_bitrate=max_video_bitrate, video_resolution=video_resolution, copyts=copyts, video_bitrate=video_bitrate, video_quality=video_quality, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, x_plex_session_identifier=x_plex_session_identifier)
        print("The response of TranscoderApi->make_decision:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->make_decision: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **transcode_type** | **str**| Type of transcode media | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **transcode_session_id** | **str**| Transcode session UUID | [optional] 
 **advanced_subtitles** | **str**| Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * &#39;burn&#39; - Burn incompatible advanced text subtitles into the video stream * &#39;text&#39; - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost | [optional] 
 **normalize_loudness** | [**BoolInt**](.md)| Normalize audio loudness using analysis results (PMS API 1.2.5). | [optional] [default to 0]
 **boost_dialog** | [**BoolInt**](.md)| Boost dialog in the audio track (PMS API 1.2.5). | [optional] [default to 0]
 **platform** | **str**| Client platform (some clients send this in addition to headers). | [optional] 
 **audio_boost** | **int**| Percentage of original audio loudness to use when transcoding (100 is equivalent to original volume, 50 is half, 200 is double, etc) | [optional] 
 **audio_channel_count** | **int**| Target video number of audio channels. | [optional] 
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
 **max_video_bitrate** | **int**| Client-side maximum video bitrate cap in kbps | [optional] 
 **video_resolution** | **str**| Cap resolution string (e.g. 1920x1080) | [optional] 
 **copyts** | [**BoolInt**](.md)| Copy timestamps instead of re-encoding them | [optional] [default to 0]
 **video_bitrate** | **int**| Target video bitrate (in kbps). | [optional] 
 **video_quality** | **int**| Target video quality. | [optional] 
 **x_plex_client_profile_extra** | **str**| See [Profile Augmentations](#section/API-Info/Profile-Augmentations) . | [optional] 
 **x_plex_client_profile_name** | **str**| Which built in Client Profile to use in the decision. Generally should only be used to specify the Generic profile. | [optional] 
 **x_plex_session_identifier** | **str**| Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) | [optional] 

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
**200** | Playback evaluation for the supplied client profile and settings. A part&#39;s decision applies to the file; each stream can have its own decision. |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**401** | Unauthorized - Authentication token is missing or invalid |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **start_transcode_session**
> bytes start_transcode_session(x_plex_client_identifier, transcode_type, extension, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id, advanced_subtitles=advanced_subtitles, platform=platform, x_plex_platform2=x_plex_platform2, fast_seek=fast_seek, audio_boost=audio_boost, audio_channel_count=audio_channel_count, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, max_video_bitrate=max_video_bitrate, video_resolution=video_resolution, copyts=copyts, video_bitrate=video_bitrate, video_quality=video_quality, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, x_plex_session_identifier=x_plex_session_identifier)

Start A Transcoding Session

Start the transcoder and return a streaming manifest or binary HTTP stream.
The [PMS API 1.2.5 reference](https://developer.plex.tv/pms/#tag/Transcoder/operation/transcodeStart)
documents start.* for HLS, DASH and HTTP streaming; the extension is not
restricted to manifest formats. Audio enhancement flags use integer 0/1.

### Example

* Api Key Authentication (token):

```python
import openplexapi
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
    api_instance = openplexapi.TranscoderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    transcode_type = 'transcode_type_example' # str | Type of transcode media
    extension = 'extension_example' # str | Requested streaming resource extension, such as m3u8 or mpd for manifests; HTTP streaming can return a media container instead.
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    transcode_session_id = 'transcode_session_id_example' # str | Transcode session UUID (optional)
    advanced_subtitles = 'burn' # str | Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * 'burn' - Burn incompatible advanced text subtitles into the video stream * 'text' - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost (optional)
    platform = 'platform_example' # str | Client platform (some clients send this in addition to headers). (optional)
    x_plex_platform2 = 'x_plex_platform_example' # str | Platform query form emitted by Playable.getStreamURL in Python PlexAPI revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd for external-player URLs; distinct from the header and lowercase platform selector. (optional)
    fast_seek = 56 # int | Fast-seek selector emitted as integer 0 or 1 by the same pinned streaming URL consumer. No server default is established. (optional)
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
    location = 'wan' # str | Network type of the client, can be used to help determine target bitrate. (optional)
    media_buffer_size = 102400 # int | Buffer size used in playback (in KB). Clients should specify a lower bound if not known exactly. This value could make the difference between transcoding and direct play on bandwidth constrained networks. (optional)
    media_index = 0 # int | Index of the media to transcode. -1 or not specified indicates let the server choose. (optional)
    music_bitrate = 5000 # int | Target bitrate for audio only files (in kbps, used to transcode). (optional)
    offset = 90.5 # float | Offset from the start of the media (in seconds). (optional)
    part_index = 0 # int | Index of the part to transcode. -1 or not specified indicates the server should join parts together in a transcode (optional)
    path = '/library/metadata/151671' # str | Internal PMS path of the media to transcode. (optional)
    peak_bitrate = 12000 # int | Maximum bitrate (in kbps) to use in ABR. (optional)
    photo_resolution = '1080x1080' # str | Target photo resolution. (optional)
    protocol = 'dash' # str | Indicates the network streaming protocol to be used for the transcode session: * 'http' - include the file in the http response such as MKV streaming * 'hls' - hls stream (RFC 8216) * 'dash' - dash stream (ISO/IEC 23009-1:2022) (optional)
    seconds_per_segment = 5 # int | Number of seconds to include in each transcoded segment (optional)
    subtitle_size = 50 # int | Percentage of original subtitle size to use when burning subtitles (100 is equivalent to original size, 50 is half, ect) (optional)
    subtitles = 'burn' # str | Indicates how subtitles should be included: * 'auto' - Compute the appropriate subtitle setting automatically * 'burn' - Burn the selected subtitle; auto if no selected subtitle * 'none' - Ignore all subtitle streams * 'sidecar' - The selected subtitle should be provided as a sidecar * 'embedded' - The selected subtitle should be provided as an embedded stream * 'segmented' - The selected subtitle should be provided as a segmented stream (optional)
    max_video_bitrate = 56 # int | Client-side maximum video bitrate cap in kbps (optional)
    video_resolution = 'video_resolution_example' # str | Cap resolution string (e.g. 1920x1080) (optional)
    copyts = 0 # BoolInt | Copy timestamps instead of re-encoding them (optional) (default to 0)
    video_bitrate = 12000 # int | Target video bitrate (in kbps). (optional)
    video_quality = 50 # int | Target video quality. (optional)
    x_plex_client_profile_extra = 'add-limitation(scope=videoCodec&scopeName=*&type=upperBound&name=video.frameRate&value=60&replace=true)+append-transcode-target-codec(type=videoProfile&context=streaming&videoCodec=h264%2Chevc&audioCodec=aac&protocol=dash)' # str | See [Profile Augmentations](#section/API-Info/Profile-Augmentations) . (optional)
    x_plex_client_profile_name = 'generic' # str | Which built in Client Profile to use in the decision. Generally should only be used to specify the Generic profile. (optional)
    x_plex_session_identifier = 'x_plex_session_identifier_example' # str | Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) (optional)

    try:
        # Start A Transcoding Session
        api_response = api_instance.start_transcode_session(x_plex_client_identifier, transcode_type, extension, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id, advanced_subtitles=advanced_subtitles, platform=platform, x_plex_platform2=x_plex_platform2, fast_seek=fast_seek, audio_boost=audio_boost, audio_channel_count=audio_channel_count, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, max_video_bitrate=max_video_bitrate, video_resolution=video_resolution, copyts=copyts, video_bitrate=video_bitrate, video_quality=video_quality, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, x_plex_session_identifier=x_plex_session_identifier)
        print("The response of TranscoderApi->start_transcode_session:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->start_transcode_session: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **transcode_type** | **str**| Type of transcode media | 
 **extension** | **str**| Requested streaming resource extension, such as m3u8 or mpd for manifests; HTTP streaming can return a media container instead. | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **transcode_session_id** | **str**| Transcode session UUID | [optional] 
 **advanced_subtitles** | **str**| Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * &#39;burn&#39; - Burn incompatible advanced text subtitles into the video stream * &#39;text&#39; - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost | [optional] 
 **platform** | **str**| Client platform (some clients send this in addition to headers). | [optional] 
 **x_plex_platform2** | **str**| Platform query form emitted by Playable.getStreamURL in Python PlexAPI revision 2423fbfff7cb293b58dc2007806dfdeb3233e2bd for external-player URLs; distinct from the header and lowercase platform selector. | [optional] 
 **fast_seek** | **int**| Fast-seek selector emitted as integer 0 or 1 by the same pinned streaming URL consumer. No server default is established. | [optional] 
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
 **max_video_bitrate** | **int**| Client-side maximum video bitrate cap in kbps | [optional] 
 **video_resolution** | **str**| Cap resolution string (e.g. 1920x1080) | [optional] 
 **copyts** | [**BoolInt**](.md)| Copy timestamps instead of re-encoding them | [optional] [default to 0]
 **video_bitrate** | **int**| Target video bitrate (in kbps). | [optional] 
 **video_quality** | **int**| Target video quality. | [optional] 
 **x_plex_client_profile_extra** | **str**| See [Profile Augmentations](#section/API-Info/Profile-Augmentations) . | [optional] 
 **x_plex_client_profile_name** | **str**| Which built in Client Profile to use in the decision. Generally should only be used to specify the Generic profile. | [optional] 
 **x_plex_session_identifier** | **str**| Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) | [optional] 

### Return type

**bytes**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/vnd.apple.mpegurl, text/html, video/x-matroska

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | MPD file (see ISO/IEC 23009-1:2022), m3u8 file (see RFC 8216), or binary http stream |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**403** | Forbidden - User does not have permission to access this resource |  -  |
**404** | Not Found - The requested resource does not exist |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **transcode_image**
> bytes transcode_image(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, url=url, format=format, width=width, height=height, quality=quality, background=background, upscale=upscale, min_size=min_size, rotate=rotate, blur=blur, saturation=saturation, opacity=opacity, chroma_subsampling=chroma_subsampling, blend_color=blend_color)

Transcode an image

Transcode an image, possibly changing format or size

### Example

* Api Key Authentication (token):

```python
import openplexapi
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
    api_instance = openplexapi.TranscoderApi(api_client)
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
    url = '/library/metadata/265/thumb/1715112705' # str | The source URL for the image to transcode.  Note, if this URL requires a token such as `X-Plex-Token`, it should be given as a query parameter to this url. (optional)
    format = 'format_example' # str | The output format for the image; defaults to jpg (optional)
    width = 56 # int | The desired width of the output image (optional)
    height = 56 # int | The desired height of the output image (optional)
    quality = 56 # int | The desired quality of the output.  -1 means the highest quality.  Defaults to -1 (optional)
    background = '#ff5522' # str | The background color to apply before painting the image.  Only really applicable if image has transparency.  Defaults to none (optional)
    upscale = 0 # BoolInt | Indicates if image should be upscaled to the desired width/height.  Defaults to false (optional) (default to 0)
    min_size = 0 # BoolInt | Indicates if image should be scaled to fit the smaller dimension.  By default (false) the image is scaled to fit within the width/height specified but if this parameter is true, it will allow overflowing one dimension to fit the other.  Essentially it is making the width/height minimum sizes of the image or sizing the image to fill the entire width/height even if it overflows one dimension. (optional) (default to 0)
    rotate = 1 # int | Obey EXIF rotation when 1; defaults to 1 according to the official PMS API 1.2.5 reference. (optional) (default to 1)
    blur = 56 # int | Apply a blur to the image, Defaults to 0 (none) (optional)
    saturation = 56 # int | Scale the image saturation by the specified percentage.  Defaults to 100 (optional)
    opacity = 56 # int | Render the image at the specified opacity percentage.  Defaults to 100 (optional)
    chroma_subsampling = 56 # int | Use the specified chroma subsambling.   - 0: 411   - 1: 420   - 2: 422   - 3: 444 Defaults to 3 (444) (optional)
    blend_color = '#ff5522' # str | The color to blend with the image.  Defaults to none (optional)

    try:
        # Transcode an image
        api_response = api_instance.transcode_image(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, url=url, format=format, width=width, height=height, quality=quality, background=background, upscale=upscale, min_size=min_size, rotate=rotate, blur=blur, saturation=saturation, opacity=opacity, chroma_subsampling=chroma_subsampling, blend_color=blend_color)
        print("The response of TranscoderApi->transcode_image:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->transcode_image: %s\n" % e)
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
 **url** | **str**| The source URL for the image to transcode.  Note, if this URL requires a token such as &#x60;X-Plex-Token&#x60;, it should be given as a query parameter to this url. | [optional] 
 **format** | **str**| The output format for the image; defaults to jpg | [optional] 
 **width** | **int**| The desired width of the output image | [optional] 
 **height** | **int**| The desired height of the output image | [optional] 
 **quality** | **int**| The desired quality of the output.  -1 means the highest quality.  Defaults to -1 | [optional] 
 **background** | **str**| The background color to apply before painting the image.  Only really applicable if image has transparency.  Defaults to none | [optional] 
 **upscale** | [**BoolInt**](.md)| Indicates if image should be upscaled to the desired width/height.  Defaults to false | [optional] [default to 0]
 **min_size** | [**BoolInt**](.md)| Indicates if image should be scaled to fit the smaller dimension.  By default (false) the image is scaled to fit within the width/height specified but if this parameter is true, it will allow overflowing one dimension to fit the other.  Essentially it is making the width/height minimum sizes of the image or sizing the image to fill the entire width/height even if it overflows one dimension. | [optional] [default to 0]
 **rotate** | **int**| Obey EXIF rotation when 1; defaults to 1 according to the official PMS API 1.2.5 reference. | [optional] [default to 1]
 **blur** | **int**| Apply a blur to the image, Defaults to 0 (none) | [optional] 
 **saturation** | **int**| Scale the image saturation by the specified percentage.  Defaults to 100 | [optional] 
 **opacity** | **int**| Render the image at the specified opacity percentage.  Defaults to 100 | [optional] 
 **chroma_subsampling** | **int**| Use the specified chroma subsambling.   - 0: 411   - 1: 420   - 2: 422   - 3: 444 Defaults to 3 (444) | [optional] 
 **blend_color** | **str**| The color to blend with the image.  Defaults to none | [optional] 

### Return type

**bytes**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: image/jpeg, image/png, image/x-portable-pixmap, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The resulting image |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**403** | Forbidden - User does not have permission to access this resource |  -  |
**404** | Not Found - The requested resource does not exist |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **transcode_music**
> SuccessResponse transcode_music(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)

Transcode Music

Audio transcode endpoint for music playback.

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
    api_instance = openplexapi.TranscoderApi(api_client)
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
        # Transcode Music
        api_response = api_instance.transcode_music(x_plex_client_identifier, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace)
        print("The response of TranscoderApi->transcode_music:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->transcode_music: %s\n" % e)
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

[**SuccessResponse**](SuccessResponse.md)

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

# **transcode_subtitles**
> bytes transcode_subtitles(x_plex_client_identifier, transcode_type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id, advanced_subtitles=advanced_subtitles, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, platform=platform, audio_boost=audio_boost, audio_channel_count=audio_channel_count, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, max_video_bitrate=max_video_bitrate, video_resolution=video_resolution, copyts=copyts, video_bitrate=video_bitrate, video_quality=video_quality, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, x_plex_session_identifier=x_plex_session_identifier)

Transcode subtitles

Only transcode subtitle streams.

### Example

* Api Key Authentication (token):

```python
import openplexapi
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
    api_instance = openplexapi.TranscoderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    transcode_type = 'transcode_type_example' # str | Type of transcode media
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    transcode_session_id = 'transcode_session_id_example' # str | Transcode session UUID (optional)
    advanced_subtitles = 'burn' # str | Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * 'burn' - Burn incompatible advanced text subtitles into the video stream * 'text' - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost (optional)
    normalize_loudness = 0 # BoolInt | Audio loudness normalization option accepted in the shared transcoding request parameters (PMS API 1.2.5). (optional) (default to 0)
    boost_dialog = 0 # BoolInt | Dialog enhancement option accepted in the shared transcoding request parameters (PMS API 1.2.5). (optional) (default to 0)
    platform = 'platform_example' # str | Client platform (some clients send this in addition to headers). (optional)
    audio_boost = 50 # int | Percentage of original audio loudness to use when transcoding (100 is equivalent to original volume, 50 is half, 200 is double, etc) (optional)
    audio_channel_count = 5 # int | Target video number of audio channels. (optional)
    auto_adjust_quality = 0 # BoolInt | Indicates the client supports ABR. (optional) (default to 0)
    auto_adjust_subtitle = 0 # BoolInt | Indicates if the server should adjust subtitles based on Voice Activity Data. (optional) (default to 0)
    direct_play = 0 # BoolInt | Indicates the client supports direct playing the indicated content. (optional) (default to 0)
    direct_stream = 0 # BoolInt | Indicates the client supports direct streaming the video of the indicated content. (optional) (default to 0)
    direct_stream_audio = 0 # BoolInt | Indicates the client supports direct streaming the audio of the indicated content. (optional) (default to 0)
    disable_resolution_rotation = 0 # BoolInt | Indicates if resolution should be adjusted for orientation. (optional) (default to 0)
    has_mde = 0 # BoolInt | Ignore client profiles when determining if direct play is possible. Only has an effect when directPlay=1 and both mediaIndex and partIndex are specified and neither are -1 (optional) (default to 0)
    location = 'wan' # str | Network type of the client, can be used to help determine target bitrate. (optional)
    media_buffer_size = 102400 # int | Buffer size used in playback (in KB). Clients should specify a lower bound if not known exactly. This value could make the difference between transcoding and direct play on bandwidth constrained networks. (optional)
    media_index = 0 # int | Index of the media to transcode. -1 or not specified indicates let the server choose. (optional)
    music_bitrate = 5000 # int | Target bitrate for audio only files (in kbps, used to transcode). (optional)
    offset = 90.5 # float | Offset from the start of the media (in seconds). (optional)
    part_index = 0 # int | Index of the part to transcode. -1 or not specified indicates the server should join parts together in a transcode (optional)
    path = '/library/metadata/151671' # str | Internal PMS path of the media to transcode. (optional)
    peak_bitrate = 12000 # int | Maximum bitrate (in kbps) to use in ABR. (optional)
    photo_resolution = '1080x1080' # str | Target photo resolution. (optional)
    protocol = 'dash' # str | Indicates the network streaming protocol to be used for the transcode session: * 'http' - include the file in the http response such as MKV streaming * 'hls' - hls stream (RFC 8216) * 'dash' - dash stream (ISO/IEC 23009-1:2022) (optional)
    seconds_per_segment = 5 # int | Number of seconds to include in each transcoded segment (optional)
    subtitle_size = 50 # int | Percentage of original subtitle size to use when burning subtitles (100 is equivalent to original size, 50 is half, ect) (optional)
    subtitles = 'burn' # str | Indicates how subtitles should be included: * 'auto' - Compute the appropriate subtitle setting automatically * 'burn' - Burn the selected subtitle; auto if no selected subtitle * 'none' - Ignore all subtitle streams * 'sidecar' - The selected subtitle should be provided as a sidecar * 'embedded' - The selected subtitle should be provided as an embedded stream * 'segmented' - The selected subtitle should be provided as a segmented stream (optional)
    max_video_bitrate = 56 # int | Client-side maximum video bitrate cap in kbps (optional)
    video_resolution = 'video_resolution_example' # str | Cap resolution string (e.g. 1920x1080) (optional)
    copyts = 0 # BoolInt | Copy timestamps instead of re-encoding them (optional) (default to 0)
    video_bitrate = 12000 # int | Target video bitrate (in kbps). (optional)
    video_quality = 50 # int | Target video quality. (optional)
    x_plex_client_profile_extra = 'add-limitation(scope=videoCodec&scopeName=*&type=upperBound&name=video.frameRate&value=60&replace=true)+append-transcode-target-codec(type=videoProfile&context=streaming&videoCodec=h264%2Chevc&audioCodec=aac&protocol=dash)' # str | See [Profile Augmentations](#section/API-Info/Profile-Augmentations) . (optional)
    x_plex_client_profile_name = 'generic' # str | Which built in Client Profile to use in the decision. Generally should only be used to specify the Generic profile. (optional)
    x_plex_session_identifier = 'x_plex_session_identifier_example' # str | Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) (optional)

    try:
        # Transcode subtitles
        api_response = api_instance.transcode_subtitles(x_plex_client_identifier, transcode_type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id, advanced_subtitles=advanced_subtitles, normalize_loudness=normalize_loudness, boost_dialog=boost_dialog, platform=platform, audio_boost=audio_boost, audio_channel_count=audio_channel_count, auto_adjust_quality=auto_adjust_quality, auto_adjust_subtitle=auto_adjust_subtitle, direct_play=direct_play, direct_stream=direct_stream, direct_stream_audio=direct_stream_audio, disable_resolution_rotation=disable_resolution_rotation, has_mde=has_mde, location=location, media_buffer_size=media_buffer_size, media_index=media_index, music_bitrate=music_bitrate, offset=offset, part_index=part_index, path=path, peak_bitrate=peak_bitrate, photo_resolution=photo_resolution, protocol=protocol, seconds_per_segment=seconds_per_segment, subtitle_size=subtitle_size, subtitles=subtitles, max_video_bitrate=max_video_bitrate, video_resolution=video_resolution, copyts=copyts, video_bitrate=video_bitrate, video_quality=video_quality, x_plex_client_profile_extra=x_plex_client_profile_extra, x_plex_client_profile_name=x_plex_client_profile_name, x_plex_session_identifier=x_plex_session_identifier)
        print("The response of TranscoderApi->transcode_subtitles:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TranscoderApi->transcode_subtitles: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **transcode_type** | **str**| Type of transcode media | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **transcode_session_id** | **str**| Transcode session UUID | [optional] 
 **advanced_subtitles** | **str**| Indicates how incompatible advanced subtitles (such as ass/ssa) should be included: * &#39;burn&#39; - Burn incompatible advanced text subtitles into the video stream * &#39;text&#39; - Transcode incompatible advanced text subtitles to a compatible text format, even if some markup is lost | [optional] 
 **normalize_loudness** | [**BoolInt**](.md)| Audio loudness normalization option accepted in the shared transcoding request parameters (PMS API 1.2.5). | [optional] [default to 0]
 **boost_dialog** | [**BoolInt**](.md)| Dialog enhancement option accepted in the shared transcoding request parameters (PMS API 1.2.5). | [optional] [default to 0]
 **platform** | **str**| Client platform (some clients send this in addition to headers). | [optional] 
 **audio_boost** | **int**| Percentage of original audio loudness to use when transcoding (100 is equivalent to original volume, 50 is half, 200 is double, etc) | [optional] 
 **audio_channel_count** | **int**| Target video number of audio channels. | [optional] 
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
 **max_video_bitrate** | **int**| Client-side maximum video bitrate cap in kbps | [optional] 
 **video_resolution** | **str**| Cap resolution string (e.g. 1920x1080) | [optional] 
 **copyts** | [**BoolInt**](.md)| Copy timestamps instead of re-encoding them | [optional] [default to 0]
 **video_bitrate** | **int**| Target video bitrate (in kbps). | [optional] 
 **video_quality** | **int**| Target video quality. | [optional] 
 **x_plex_client_profile_extra** | **str**| See [Profile Augmentations](#section/API-Info/Profile-Augmentations) . | [optional] 
 **x_plex_client_profile_name** | **str**| Which built in Client Profile to use in the decision. Generally should only be used to specify the Generic profile. | [optional] 
 **x_plex_session_identifier** | **str**| Unique per client playback session.  Used if a client can playback multiple items at a time (such as a browser with multiple tabs) | [optional] 

### Return type

**bytes**

### Authorization

[token](../README.md#token)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: text/srt, text/html

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Transcoded subtitle file |  -  |
**400** | Bad Request - Invalid parameters or malformed request |  -  |
**403** | Forbidden - User does not have permission to access this resource |  -  |
**404** | Not Found - The requested resource does not exist |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **trigger_fallback**
> trigger_fallback(x_plex_client_identifier, transcode_type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id)

Manually trigger a transcoder fallback

Manually trigger a transcoder fallback ex: HEVC to h.264 or hw to sw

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
    api_instance = openplexapi.TranscoderApi(api_client)
    x_plex_client_identifier = 'abc123' # str | An opaque identifier unique to the client
    transcode_type = 'transcode_type_example' # str | Type of transcode media
    x_plex_product = 'Plex for Roku' # str | The name of the client product (optional)
    x_plex_version = '2.4.1' # str | The version of the client application (optional)
    x_plex_platform = 'Roku' # str | The platform of the client (optional)
    x_plex_platform_version = '4.3 build 1057' # str | The version of the platform (optional)
    x_plex_device = 'Roku 3' # str | A relatively friendly name for the client device (optional)
    x_plex_model = '4200X' # str | A potentially less friendly identifier for the device model (optional)
    x_plex_device_vendor = 'Roku' # str | The device vendor (optional)
    x_plex_device_name = 'Living Room TV' # str | A friendly name for the client (optional)
    x_plex_marketplace = 'googlePlay' # str | The marketplace on which the client application is distributed (optional)
    transcode_session_id = 'transcode_session_id_example' # str | Transcode session UUID (optional)

    try:
        # Manually trigger a transcoder fallback
        api_instance.trigger_fallback(x_plex_client_identifier, transcode_type, x_plex_product=x_plex_product, x_plex_version=x_plex_version, x_plex_platform=x_plex_platform, x_plex_platform_version=x_plex_platform_version, x_plex_device=x_plex_device, x_plex_model=x_plex_model, x_plex_device_vendor=x_plex_device_vendor, x_plex_device_name=x_plex_device_name, x_plex_marketplace=x_plex_marketplace, transcode_session_id=transcode_session_id)
    except Exception as e:
        print("Exception when calling TranscoderApi->trigger_fallback: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_plex_client_identifier** | **str**| An opaque identifier unique to the client | 
 **transcode_type** | **str**| Type of transcode media | 
 **x_plex_product** | **str**| The name of the client product | [optional] 
 **x_plex_version** | **str**| The version of the client application | [optional] 
 **x_plex_platform** | **str**| The platform of the client | [optional] 
 **x_plex_platform_version** | **str**| The version of the platform | [optional] 
 **x_plex_device** | **str**| A relatively friendly name for the client device | [optional] 
 **x_plex_model** | **str**| A potentially less friendly identifier for the device model | [optional] 
 **x_plex_device_vendor** | **str**| The device vendor | [optional] 
 **x_plex_device_name** | **str**| A friendly name for the client | [optional] 
 **x_plex_marketplace** | **str**| The marketplace on which the client application is distributed | [optional] 
 **transcode_session_id** | **str**| Transcode session UUID | [optional] 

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
**404** | Session ID does not exist |  -  |
**412** | Transcode could not fallback |  -  |
**500** | Transcode failed to fallback |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

