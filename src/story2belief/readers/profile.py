"""Schema for an AI-reader profile.

This is the canonical data contract that drives Layer 2. Update
``docs/09-reader-trait-schema.md`` whenever this file changes.

The profile separates three roles (see ``docs/09-reader-trait-schema.md``):

- :class:`NarrativeSusceptibility` -- how an agent tends to respond to
  narratives (transportability, empathy, need for cognition, need for affect).
- :class:`ReaderPseudoBig5` -- a compact common dispositional space in which
  both readers and characters are represented and compared. Not a claim of
  genuine personality; a parameterised behavioural disposition.
- :class:`ContextualVariables` -- genre/topic familiarity, baseline moral
  profile, and optional habitual-reading traits.

Reader-character similarity is computed from the Pseudo-Big Five vectors in
:mod:`story2belief.readers.similarity` and treated as a *predictor* of
perceived similarity and character alignment, not as identification itself.
All scalar trait scores use a **1-7** scale unless otherwise documented.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from story2belief.narrative.schema import FoundationDistribution

#: Reader Pseudo-Big Five tuple order used by the similarity function:
#: (Openness, Conscientiousness, Extraversion, Agreeableness, Emotional
#: stability). Each component is a 1-7 float.
PseudoBig5Order = ("openness", "conscientiousness", "extraversion", "agreeableness", "emotional_stability")


@dataclass(frozen=True, slots=True)
class NarrativeSusceptibility:
    """Reader susceptibility traits (how the agent responds to narratives).

    Distilled from van Laer et al. (2014), Mazzocco et al. (2010),
    Appel & Richter (2010), Zwarun & Hall (2012), and Thompson et al. (2018).
    All fields are on a 1-7 scale.

    Parameters
    ----------
    transportability : float
        Dispositional tendency to become transported (Mazzocco et al. 2010).
    empathy : float
        Trait empathy (IRI / Thompson et al. 2018).
    need_for_cognition : float
        Preference for effortful cognition (Zwarun & Hall 2012).
    need_for_affect : float
        Motivation to approach emotion (Appel & Richter 2010).
    """

    transportability: float = 4.0
    empathy: float = 4.0
    need_for_cognition: float = 4.0
    need_for_affect: float = 4.0


@dataclass(frozen=True, slots=True)
class ReaderPseudoBig5:
    """Compact Pseudo-Big Five vector for the reader (1-7 per dimension).

    Provides the common low-dimensional space shared with
    :class:`story2belief.narrative.schema.CharacterPseudoBig5`. ``emotional_
    stability`` is the exposed dimension (high = stable); the internal SentiArt
    coding is neuroticism, reversed at that boundary. This is a parameterised
    behavioural disposition, **not** a validated personality measurement. For
    the prototype the dimensions are assigned experimentally (see
    ``configs/reader_profiles.yaml``).
    """

    openness: float = 4.0
    conscientiousness: float = 4.0
    extraversion: float = 4.0
    agreeableness: float = 4.0
    emotional_stability: float = 4.0

    def as_tuple(self) -> tuple[float, float, float, float, float]:
        """Return the vector in :data:`PseudoBig5Order`."""
        return (
            self.openness,
            self.conscientiousness,
            self.extraversion,
            self.agreeableness,
            self.emotional_stability,
        )


@dataclass(frozen=True, slots=True)
class ContextualVariables:
    """Contextual reader variables (1-7 scale unless documented).

    Parameters
    ----------
    genre_familiarity : float
        Familiarity with the text's genre.
    topic_familiarity : float
        Familiarity with the text's topic.
    baseline_moral_profile : FoundationDistribution
        Pre-existing moral-foundations profile, used for Layer-3 deltas.
    sensation_seeking : float or None
        Optional: independent transportation predictor (Thompson et al. 2018).
    reading_exposure : float or None
        Optional: habitual exposure to literary fiction (ART family).
    """

    genre_familiarity: float = 4.0
    topic_familiarity: float = 4.0
    baseline_moral_profile: FoundationDistribution = field(
        default_factory=FoundationDistribution
    )

    #: Optional habitual-reading traits, retained for later factorial designs.
    sensation_seeking: float | None = None
    reading_exposure: float | None = None


@dataclass(frozen=True, slots=True)
class ReaderProfile:
    """A single AI-reader profile.

    Values are theory-constrained synthetic samples assigned experimentally,
    not empirically calibrated population estimates. See
    ``docs/09-reader-trait-schema.md``.
    """

    reader_id: str

    narrative_susceptibility: NarrativeSusceptibility = field(
        default_factory=NarrativeSusceptibility
    )
    pseudo_big5: ReaderPseudoBig5 = field(default_factory=ReaderPseudoBig5)
    contextual_variables: ContextualVariables = field(
        default_factory=ContextualVariables
    )

    #: Legacy field retained for compatibility. Delayed access is assigned per condition.
    source_memory_decay: float = 0.0


@dataclass(frozen=True, slots=True)
class SwasResponse:
    """Adapted SWAS self-report -- the four validated subscales.

    Only the four aggregated Kuijpers et al. (2014) subscale scores are stored;
    the 18 items live in the prompt as the internal rating rubric. Story2Belief
    extensions (perceived realism, character response, moral response) are
    stored separately on :class:`ReadingResponse` and are explicitly *not*
    components of the validated SWAS. Item text is loaded from
    ``configs/instruments/swas.yaml``; see ``docs/07-swas-adaptation.md``.
    """

    attention: float = 0.0
    emotional_engagement: float = 0.0
    mental_imagery: float = 0.0
    transportation: float = 0.0


@dataclass(frozen=True, slots=True)
class PerceivedRealism:
    """Reader-judged perceived realism (Story2Belief extension, three dims).

    Perceived realism is a reader judgment, not an automatically extracted text
    property. Text-side cues live in
    :class:`story2belief.narrative.schema.RealismAffordances`.

    Parameters
    ----------
    plausibility : float
        Could events, motives, and reactions occur under the story's conditions?
    experiential_recognisability : float
        Are the emotions, relationships, and conflicts recognisable?
    narrative_consistency : float
        Does the represented world remain coherent on its own terms?
    """

    plausibility: float = 0.0
    experiential_recognisability: float = 0.0
    narrative_consistency: float = 0.0


@dataclass(frozen=True, slots=True)
class CharacterResponse:
    """Reader-relative character response (Story2Belief extension).

    Both fields are elicited from the agent *after* reading, keyed by character
    name. They are reader-response outputs, not mechanically determined by the
    Pseudo-Big Five distance -- that structural similarity is a separate
    predictor stored on :attr:`ReadingResponse.character_similarity`.

    Parameters
    ----------
    alignment : dict[str, float]
        Per-character alignment (how aligned/sympathetic the agent feels).
    perceived_similarity : dict[str, float]
        Per-character perceived similarity elicited after reading
        (Ooms et al. 2019).
    """

    alignment: dict[str, float] = field(default_factory=dict)
    perceived_similarity: dict[str, float] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class MoralResponse:
    """Reader moral response (Story2Belief extension).

    Parameters
    ----------
    interpreted_proposition : str
        The moral proposition the agent takes the story to make.
    uptake_confidence : float
        Confidence in the interpreted proposition, 0-10.
    """

    interpreted_proposition: str = ""
    uptake_confidence: float = 0.0


@dataclass(frozen=True, slots=True)
class ReadingResponse:
    """Output of one reader-agent reading one text.

    The chain the design tests: reader-character Pseudo-Big Five similarity ->
    perceived similarity -> character alignment / emotional engagement ->
    transportation and moral uptake.
    """

    reader_id: str
    text_id: str

    swas: SwasResponse = field(default_factory=SwasResponse)
    perceived_realism: PerceivedRealism = field(default_factory=PerceivedRealism)
    character_response: CharacterResponse = field(default_factory=CharacterResponse)
    moral_response: MoralResponse = field(default_factory=MoralResponse)

    interpretation: str = ""

    #: Per-character structural Pseudo-Big Five similarity in [0, 1], computed by
    #: :func:`story2belief.readers.similarity.pseudo_big5_similarity`. A
    #: predictor injected into the prompt as a hint, not a forced rating.
    character_similarity: dict[str, float] = field(default_factory=dict)
