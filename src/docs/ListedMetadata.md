# ListedMetadata

A library item returned by a section listing. Attribute selection can leave empty tag objects or parts with only their size.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** | The title of the metadata item. | [optional] 
**type** | **str** | The type of the video item, such as &#x60;movie&#x60;, &#x60;episode&#x60;, or &#x60;clip&#x60;. | [optional] 
**absolute_index** | **int** | When present, contains the disc number for a track on multi-disc albums. | [optional] 
**added_at** | **int** | In units of seconds since the epoch, returns the time at which the item was added to the library. | [optional] 
**art** | **str** | When present, the URL for the background artwork for the item. | [optional] 
**art_blur_hash** | **str** | Blur hash for background art. | [optional] 
**audience_rating** | **float** | Some rating systems separate reviewer ratings from audience ratings | [optional] 
**audience_rating_image** | **str** | A URI representing the image to be shown with the audience rating (e.g. rottentomatoes://image.rating.spilled). | [optional] 
**banner** | **str** | When present, the URL for a banner graphic for the item. | [optional] 
**chapter_source** | **str** | When present, indicates the source for the chapters in the media file. Can be media (the chapters were embedded in the media itself), agent (a metadata agent computed them), or mixed (a combination of the two). | [optional] 
**child_count** | **int** | The number of child items associated with this media item. | [optional] 
**composite** | **str** | When present, the URL for a composite image for descendent items (e.g. photo albums or playlists). | [optional] 
**content_rating** | **str** | If known, the content rating (e.g. MPAA) for an item. | [optional] 
**distance** | **int** | Levenshtein distance for voice search results. | [optional] 
**duration** | **int** | When present, the duration for the item, in units of milliseconds. | [optional] 
**edition_title** | **str** | Edition string (e.g. \&quot;Director&#39;s Cut\&quot;). | [optional] 
**enable_credits_marker_generation** | **bool** | Whether credits marker generation is enabled for this item. | [optional] 
**filter** | [**List[Filter]**](Filter.md) | Typically only seen in metadata at a library&#39;s top level | [optional] 
**grandparent_art** | **str** | The &#x60;art&#x60; of the grandparent | [optional] 
**grandparent_guid** | **str** | The GUID of the grandparent media item. | [optional] 
**grandparent_hero** | **str** | The &#x60;hero&#x60; of the grandparent | [optional] 
**grandparent_key** | **str** | The &#x60;key&#x60; of the grandparent | [optional] 
**grandparent_rating_key** | **str** | The &#x60;ratingKey&#x60; of the grandparent | [optional] 
**grandparent_theme** | **str** | The &#x60;theme&#x60; of the grandparent | [optional] 
**grandparent_thumb** | **str** | The &#x60;thumb&#x60; of the grandparent | [optional] 
**grandparent_title** | **str** | The &#x60;title&#x60; of the grandparent | [optional] 
**guid** | **str** | The globally unique identifier for the media item. | [optional] 
**external_guids** | [**List[ExternalGuid]**](ExternalGuid.md) |  | [optional] 
**hero** | **str** | When present, the URL for a hero image for the item. | [optional] 
**image** | [**List[Image]**](Image.md) |  | [optional] 
**index** | **int** | When present, this represents the episode number for episodes, season number for seasons, or track number for audio tracks. | [optional] 
**key** | **str** | The key at which the item&#39;s details can be fetched, for example when the item is returned in a hub. | [optional] 
**language_override** | **str** | Per-item language override. | [optional] 
**last_rated_at** | **int** | Timestamp of the last user rating. | [optional] 
**last_viewed_at** | [**StrictInt**](StrictInt.md) |  | [optional] 
**leaf_count** | **int** | For shows and seasons, contains the number of total episodes. | [optional] 
**originally_available_at** | **str** | The original release or capture date as reported by the server. Values can be a date (YYYY-MM-DD), a date with a time (YYYY-MM-DD HH:MM:SS), or an ISO 8601 timestamp. Preserve the string representation so higher-resolution timestamps are not reduced to a date-only value. | [optional] 
**original_title** | **str** | When present, used to indicate an item&#39;s original title, e.g. a movie&#39;s foreign title. | [optional] 
**parent_guid** | **str** | The GUID of the parent media item. | [optional] 
**parent_hero** | **str** | The &#x60;hero&#x60; of the parent | [optional] 
**parent_index** | **int** | The &#x60;index&#x60; of the parent | [optional] 
**parent_key** | **str** | The &#x60;key&#x60; of the parent | [optional] 
**parent_rating_key** | **str** | The &#x60;ratingKey&#x60; of the parent | [optional] 
**parent_thumb** | **str** | The &#x60;thumb&#x60; of the parent | [optional] 
**parent_title** | **str** | The &#x60;title&#x60; of the parent | [optional] 
**playlist_item_id** | **int** | Item ID within a playlist. | [optional] 
**primary_extra_key** | **str** | Indicates that the item has a primary extra; for a movie, this is a trailer, and for a music track it is a music video. The URL points to the metadata details endpoint for the item. | [optional] 
**prompt** | **str** | Prompt to give the user for this directory (such as &#x60;Search Movies&#x60;) | [optional] 
**rating_count** | **int** | Number of ratings under this metadata | [optional] 
**rating_image** | **str** | When present, indicates an image to be shown with the rating. This is passed back as a small set of defined URI values, e.g. rottentomatoes://image.rating.rotten. | [optional] 
**rating_key** | **str** | This is the opaque string to be passed into timeline, scrobble, and rating endpoints to identify them.  While it often appears to be numeric, this is not guaranteed. | [optional] 
**sort** | [**List[Sort]**](Sort.md) | Typically only seen in metadata at a library&#39;s top level | [optional] 
**search** | **bool** | Indicates this is a search directory | [optional] 
**secondary** | **bool** | Used by old clients to provide nested menus allowing for primative (but structured) navigation. | [optional] 
**skip_children** | [**MetaItemSkipChildren**](MetaItemSkipChildren.md) |  | [optional] 
**skip_parent** | [**MetaItemSkipParent**](MetaItemSkipParent.md) |  | [optional] 
**slug** | **str** | URL-friendly slug for the item. | [optional] 
**source_uri** | **str** | Remote or shared server item URI. | [optional] 
**studio** | **str** | When present, the studio or label which produced an item (e.g. movie studio for movies, record label for albums). | [optional] 
**subtype** | **str** | The subtype of the video item, such as &#x60;photo&#x60; when the video item is in a photo library | [optional] 
**summary** | **str** | When present, the extended textual information about the item (e.g. movie plot, artist biography, album review). | [optional] 
**tagline** | **str** | When present, a pithy one-liner about the item (usually only seen for movies). | [optional] 
**theme** | **str** | When present, the URL for theme music for the item (usually only for TV shows). | [optional] 
**thumb** | **str** | When present, the URL for the poster or thumbnail for the item. When available for types like movie, it will be the poster graphic, but fall-back to the extracted media thumbnail. | [optional] 
**thumb_blur_hash** | **str** | Blur hash for thumbnail. | [optional] 
**title_sort** | **str** | Whene present, this is the string used for sorting the item. It&#39;s usually the title with any leading articles removed (e.g. “Simpsons”). | [optional] 
**updated_at** | **int** | In units of seconds since the epoch, returns the time at which the item was last changed (e.g. had its metadata updated). | [optional] 
**use_original_title** | [**MetaItemUseOriginalTitle**](MetaItemUseOriginalTitle.md) |  | [optional] 
**user_rating** | **float** | When the user has rated an item, this contains the user rating | [optional] 
**view_count** | **int** | When a users has completed watched or listened to an item, this attribute contains the number of consumptions. | [optional] 
**viewed_leaf_count** | **int** | For shows and seasons, contains the number of viewed episodes. | [optional] 
**view_offset** | **int** | When a user is in the process of viewing or listening to this item, this attribute contains the current offset, in units of milliseconds. | [optional] 
**year** | **int** | When present, the year associated with the item&#39;s release (e.g. release year for a movie). | [optional] 
**library_section_id** | **int** | The library section containing this metadata item, when reported by the server. | [optional] 
**skip_count** | **int** | Number of times this track has been skipped. | [optional] 
**music_analysis_version** | [**ListedMusicAnalysisVersion**](ListedMusicAnalysisVersion.md) |  | [optional] 
**autotag** | [**List[MetadataTag]**](MetadataTag.md) |  | [optional] 
**country** | [**List[MetadataTag]**](MetadataTag.md) |  | [optional] 
**director** | [**List[MetadataTag]**](MetadataTag.md) |  | [optional] 
**genre** | [**List[MetadataTag]**](MetadataTag.md) |  | [optional] 
**media** | [**List[MetadataMedia]**](MetadataMedia.md) |  | [optional] 
**rating** | **float** | When present, the rating for the item. The exact meaning and representation depends on where the rating was sourced from. | [optional] 
**external_ratings** | [**List[ExternalRating]**](ExternalRating.md) | Ratings supplied by external sources. | [optional] 
**role** | [**List[MetadataTag]**](MetadataTag.md) |  | [optional] 
**writer** | [**List[MetadataTag]**](MetadataTag.md) |  | [optional] 
**ultra_blur_colors** | [**UltraBlurColors**](UltraBlurColors.md) |  | [optional] 
**content_rating_age** | **int** | Age associated with the content rating, when supplied in a library listing. No universal range or presence guarantee is inferred from the recorded fixture. | [optional] 
**loudness_analysis_version** | **str** | Loudness analysis version reported for a library item. | [optional] 
**parent_slug** | **str** | URL-friendly slug for the item. | [optional] 
**parent_studio** | **str** | When present, the studio or label which produced an item (e.g. movie studio for movies, record label for albums). | [optional] 
**parent_year** | **int** | When present, the year associated with the item&#39;s release (e.g. release year for a movie). | [optional] 

## Example

```python
from openplexapi.models.listed_metadata import ListedMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of ListedMetadata from a JSON string
listed_metadata_instance = ListedMetadata.from_json(json)
# print the JSON string representation of the object
print(ListedMetadata.to_json())

# convert the object into a dict
listed_metadata_dict = listed_metadata_instance.to_dict()
# create an instance of ListedMetadata from a dict
listed_metadata_from_dict = ListedMetadata.from_dict(listed_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


