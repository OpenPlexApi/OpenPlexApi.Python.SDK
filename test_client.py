from pydantic import ValidationError

from openplexapi.models.active_playback_metadata import ActivePlaybackMetadata
from openplexapi.models.part_decision import PartDecision
from openplexapi.models.session_part import SessionPart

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
