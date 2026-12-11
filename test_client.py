from pydantic import ValidationError

from openplexapi.models.active_playback_metadata import ActivePlaybackMetadata
from openplexapi.models.part_decision import PartDecision
from openplexapi.models.session_part import SessionPart

from openplexapi.models.detail_metadata import DetailMetadata

def test_detail_metadata_preserves_scalar_and_external_guid_rating():
    model = DetailMetadata.model_validate({
        "guid": "plex://movie/example",
        "Guid": [{"id": "imdb://tt1234567"}],
        "rating": 8.5,
        "Rating": [{"image": "rottentomatoes://image.rating.upright", "value": 91.0}],
    })

    assert model.to_dict() == {
        "guid": "plex://movie/example",
        "Guid": [{"id": "imdb://tt1234567"}],
        "rating": 8.5,
        "Rating": [{"image": "rottentomatoes://image.rating.upright", "value": 91.0}],
    }
def test_last_viewed_at_scalar_roundtrip_and_validation():
    model = ActivePlaybackMetadata.model_validate({"lastViewedAt": 1700000000})
    assert model.to_dict()["lastViewedAt"] == 1700000000
    assert ActivePlaybackMetadata.from_dict({"lastViewedAt": None}).last_viewed_at is None

    try:
        ActivePlaybackMetadata.model_validate({"lastViewedAt": "1700000000"})
    except ValidationError:
        pass
    else:
        raise AssertionError("lastViewedAt must remain a strict integer")

def test_nested_model_roundtrip_and_none_enum():
    model = SessionPart.from_dict({"id": 1, "decision": "none"})
    assert model.decision is PartDecision.None_
    assert model.to_dict()["decision"] == "none"
    assert SessionPart.from_dict({"id": 1, "decision": None}).decision is None

from openplexapi.models.stream_album_gain import StreamAlbumGain
from openplexapi.models.stream_album_peak import StreamAlbumPeak
from openplexapi.models.stream_album_range import StreamAlbumRange
from openplexapi.models.stream_gain import StreamGain
from openplexapi.models.stream_min_lines import StreamMinLines
from openplexapi.models.stream_user_id import StreamUserID

import pytest
def test_generator_attributes_package_to_openplex_api_maintainers():
    from pathlib import Path

    config = Path("openapi-generator-config.yaml").read_text()
    assert "infoName: OpenPlex API Maintainers" in config
    assert "infoEmail: OpenPlexApi@pm.me" in config


@pytest.mark.parametrize("model,value", [
    (StreamAlbumGain, 1.25), (StreamAlbumGain, "1.25"),
    (StreamAlbumPeak, 1.25), (StreamAlbumPeak, "1.25"),
    (StreamAlbumRange, 1.25), (StreamAlbumRange, "1.25"),
    (StreamGain, 1.25), (StreamGain, "1.25"),
    (StreamMinLines, 1), (StreamMinLines, "1"),
    (StreamUserID, 1), (StreamUserID, "1"),
])
def test_stream_numeric_unions_preserve_number_and_string_wire_values(model, value):
    result = model.from_dict(value)
    assert result.to_dict() == value

def test_stream_numeric_unions_reject_values_outside_the_wire_union():
    with pytest.raises(ValueError):
        StreamMinLines.from_dict(1.25)



def test_generated_calls_route_services_and_keep_credentials_isolated(monkeypatch):
    from openplexapi.api.discover_provider_api import DiscoverProviderApi
    from openplexapi.api.general_api import GeneralApi
    from openplexapi.api.plex_tv_v2_authentication_api import PlexTvV2AuthenticationApi
    from openplexapi.api_client import ApiClient
    from openplexapi.configuration import Configuration

    requests = []

    class Response:
        status = 200
        reason = "OK"
        headers = {"content-type": "application/json"}

        def __init__(self, data):
            self.data = data

        def read(self):
            return self.data
    def request(method, url, headers=None, body=None, post_params=None, _request_timeout=None):
        requests.append((method, url, headers or {}, body, post_params))
        payload = b"[]" if url.endswith("/features") else b'{"MediaContainer": {"machineIdentifier": "pms-test"}}'
        return Response(payload)

    client = ApiClient(Configuration(host="http://pms.example.test:32400"))
    monkeypatch.setattr(client.rest_client, "request", request)
    GeneralApi(client).get_identity()
    assert requests[-1][1] == "http://pms.example.test:32400/identity"
    assert requests[-1][2]["Accept"] == "application/json"

    cloud_client = ApiClient(Configuration(host="http://wrong-host.example.test"))
    cloud_client.configuration.api_key["token"] = "cloud-secret"
    monkeypatch.setattr(cloud_client.rest_client, "request", request)
    PlexTvV2AuthenticationApi(cloud_client).get_features()
    assert requests[-1][1] == "https://plex.tv/api/v2/features"
    assert requests[-1][2]["X-Plex-Token"] == "cloud-secret"

    discover_client = ApiClient(Configuration(host="http://wrong-host.example.test"))
    monkeypatch.setattr(discover_client.rest_client, "request", request)
    DiscoverProviderApi(discover_client).get_watchlist("discover-client")
    assert requests[-1][1] == "https://discover.provider.plex.tv/library/sections/watchlist/all"
    assert "X-Plex-Token" not in requests[-1][2]
    assert requests[-1][2]["X-Plex-Client-Identifier"] == "discover-client"
