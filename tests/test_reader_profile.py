"""Schema-shape tests for the reader layer."""

from __future__ import annotations

from story2belief.readers.profile import (
    CharacterResponse,
    MoralResponse,
    NarrativeSusceptibility,
    PerceivedRealism,
    ReaderProfile,
    ReaderPseudoBig5,
    ReadingResponse,
    SwasResponse,
)


def test_reader_profile_has_default_traits() -> None:
    p = ReaderProfile(reader_id="r0001")
    assert 1.0 <= p.narrative_susceptibility.transportability <= 7.0
    assert 1.0 <= p.narrative_susceptibility.empathy <= 7.0
    assert 1.0 <= p.pseudo_big5.openness <= 7.0
    assert 0.0 <= p.source_memory_decay <= 1.0


def test_pseudo_big5_as_tuple_order() -> None:
    vec = ReaderPseudoBig5(
        openness=1.0,
        conscientiousness=2.0,
        extraversion=3.0,
        agreeableness=4.0,
        emotional_stability=5.0,
    )
    assert vec.as_tuple() == (1.0, 2.0, 3.0, 4.0, 5.0)


def test_reading_response_carries_extension_fields() -> None:
    resp = ReadingResponse(
        reader_id="r0001",
        text_id="demo",
        swas=SwasResponse(),
        perceived_realism=PerceivedRealism(),
        character_response=CharacterResponse(),
        moral_response=MoralResponse(),
        interpretation="placeholder",
    )
    assert isinstance(resp.swas, SwasResponse)
    assert isinstance(resp.perceived_realism, PerceivedRealism)
    assert isinstance(resp.character_response, CharacterResponse)
    assert isinstance(resp.moral_response, MoralResponse)
    assert resp.character_similarity == {}


def test_narrative_susceptibility_defaults() -> None:
    ns = NarrativeSusceptibility()
    assert ns.need_for_affect == 4.0
    assert ns.need_for_cognition == 4.0
