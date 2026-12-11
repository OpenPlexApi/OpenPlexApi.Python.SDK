# UserProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auto_select_audio** | **bool** | If the account has automatically select audio and subtitle tracks enabled | [default to True]
**auto_select_subtitle** | [**UserProfileAutoSelectSubtitle**](UserProfileAutoSelectSubtitle.md) |  | [default to UserProfileAutoSelectSubtitle.NUMBER_ManuallySelected]
**default_audio_accessibility** | [**UserProfileDefaultAudioAccessibility**](UserProfileDefaultAudioAccessibility.md) |  | [optional] [default to UserProfileDefaultAudioAccessibility.NUMBER_PreferNonAccessibility]
**default_audio_language** | **str** | The preferred audio language for the account | 
**default_audio_languages** | **List[str]** | The preferred audio languages for the account | [optional] 
**default_subtitle_accessibility** | [**UserProfileDefaultSubtitleAccessibility**](UserProfileDefaultSubtitleAccessibility.md) |  | [default to UserProfileDefaultSubtitleAccessibility.NUMBER_PreferNonSdh]
**default_subtitle_forced** | [**UserProfileDefaultSubtitleForced**](UserProfileDefaultSubtitleForced.md) |  | [default to UserProfileDefaultSubtitleForced.NUMBER_PreferNonForced]
**default_subtitle_language** | **str** | The preferred subtitle language for the account | 
**default_subtitle_languages** | **List[str]** | The preferred subtitle languages for the account | [optional] 
**media_reviews_languages** | **List[str]** | The languages for media reviews visibility | [optional] 
**media_reviews_visibility** | [**UserProfileMediaReviewsVisibility**](UserProfileMediaReviewsVisibility.md) |  | [default to UserProfileMediaReviewsVisibility.NUMBER_NoOne]
**watched_indicator** | [**UserProfileWatchedIndicator**](UserProfileWatchedIndicator.md) |  | [default to UserProfileWatchedIndicator.NUMBER_None]
**media_posts_visibility** | **bool** | Account media-post visibility flag, observed in Plex.tv v2 GET /user JSON on 2026-12-05. | [optional] 
**clear_logos_visibility** | **bool** | Account clear-logo visibility flag, observed in Plex.tv v2 GET /user JSON on 2026-12-05. | [optional] 

## Example

```python
from openplexapi.models.user_profile import UserProfile

# TODO update the JSON string below
json = "{}"
# create an instance of UserProfile from a JSON string
user_profile_instance = UserProfile.from_json(json)
# print the JSON string representation of the object
print(UserProfile.to_json())

# convert the object into a dict
user_profile_dict = user_profile_instance.to_dict()
# create an instance of UserProfile from a dict
user_profile_from_dict = UserProfile.from_dict(user_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


