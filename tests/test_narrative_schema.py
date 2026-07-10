"""Schema-shape tests for the narrative layer."""

from __future__ import annotations

from story2belief.narrative.schema import (
    AffectiveDynamics,
    CharacterProfile,
    CharacterPseudoBig5,
    FoundationDistribution,
    ImageryAffordances,
    MoralFraming,
    MoralProposition,
    NarrativeCoherence,
    NarrativeFeatures,
    NarrativeForm,
    PlotDynamics,
    RealismAffordances,
    TraitWithEvidence,
)


def test_narrative_features_constructs_with_defaults() -> None:
    nf = NarrativeFeatures(
        text_id="demo",
        title="Demo",
        genre="fairy_tale",
        language="en",
    )
    assert isinstance(nf.narrative_form, NarrativeForm)
    assert isinstance(nf.imagery_affordances, ImageryAffordances)
    assert isinstance(nf.affective_dynamics, AffectiveDynamics)
    assert isinstance(nf.plot_dynamics, PlotDynamics)
    assert isinstance(nf.narrative_coherence, NarrativeCoherence)
    assert isinstance(nf.realism_affordances, RealismAffordances)
    assert isinstance(nf.moral_framing, MoralFraming)
    assert nf.characters == ()


def test_moral_proposition_has_foundations() -> None:
    prop = MoralProposition(text="Be kind to strangers.")
    assert isinstance(prop.foundations, FoundationDistribution)


def test_character_profile_pseudo_big5_carries_evidence() -> None:
    profile = CharacterProfile(
        name="Gerda",
        pseudo_big5=CharacterPseudoBig5(
            agreeableness=TraitWithEvidence(
                score=6.5, evidence=("She forgave the robber girl.",)
            )
        ),
    )
    assert isinstance(profile.pseudo_big5, CharacterPseudoBig5)
    assert profile.pseudo_big5.agreeableness.score == 6.5
    assert profile.pseudo_big5.agreeableness.evidence
