"""Schema for the output of the narrative-analysis pipeline.

This is the canonical data contract between Layer 1 and Layers 2 and 3.
Update :doc:`docs/08-narrative-feature-schema.md` whenever this file changes.

The schema is organized into **six absorption-relevant text-feature families**
plus a separate **moral-framing family**, following the revised architecture in
``docs/04-narrative-pipeline.md``:

1. :class:`NarrativeForm` -- narrative perspective and character access.
2. :class:`ImageryAffordances` -- textual qualities that facilitate imagery.
3. :class:`AffectiveDynamics` -- how emotion is organized across time.
4. :class:`PlotDynamics` -- event progression and attentional pull.
5. :class:`NarrativeCoherence` -- intelligibility of the story model.
6. :class:`RealismAffordances` -- text-side cues for perceived realism.
7. :class:`MoralFraming` -- values and propositions available for uptake.

Text features are treated as **potential antecedents** of reading experience;
the SWAS dimensions (Layer 2) are the reader-response outcomes. Feature-to-SWAS
links are validation hypotheses, not predetermined scoring rules. Reader-relative
constructs (sympathy, empathy, perceived similarity, character alignment) live on
:class:`story2belief.readers.profile.ReadingResponse`, not here.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

#: Scene-level focalization type. ``external`` denotes a narrator who observes
#: characters from outside without access to their consciousness.
FocalizationType = Literal[
    "first_person",
    "close_third",
    "omniscient",
    "multi_perspective",
    "external",
]

#: Optional inclusive character-interval pointing into the source text.
#: Provided by ``langextract`` for moral propositions and other grounded items.
CharInterval = tuple[int, int]


# --------------------------------------------------------------------------- #
# 1. Narrative perspective and character access
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class NarrativeForm:
    """Narrative perspective and character access (family 1).

    Grammatical point of view alone is too coarse; the response-relevant
    construct is the combination of focalization, interiority access, and
    character salience. Analysed primarily at scene level. Expected to relate
    to SWAS emotional engagement.

    Parameters
    ----------
    focalization : FocalizationType
        Dominant scene-level focalization.
    focalizing_character : str
        Name of the character through whom the narrative is focalized, if any.
    interiority_access : float
        Degree of access to thoughts, perceptions, and emotions, in [0, 1].
    protagonist_salience : float
        Salience of the protagonist relative to other characters, in [0, 1].
    goal_clarity : float
        Clarity of character goals and motivations, in [0, 1].
    focalization_confidence : float
        Extractor confidence for ``focalization``, in [0, 1].
    """

    focalization: FocalizationType = "close_third"
    focalizing_character: str = ""
    interiority_access: float = 0.0
    protagonist_salience: float = 0.0
    goal_clarity: float = 0.0
    focalization_confidence: float = 0.0


# --------------------------------------------------------------------------- #
# 2. Imagery affordances
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class ImageryAffordances:
    """Textual qualities that facilitate mental representations (family 2).

    Corresponds to the SWAS mental-imagery dimension. Lexical concreteness can
    use Brysbaert norms as a baseline; contextual analysis (``langextract``)
    supplies sensory/spatial spans.

    Parameters
    ----------
    lexical_concreteness : float
        Mean lexical concreteness in [0, 1] (e.g. Brysbaert-norm baseline).
    sensory_detail : float
        Density of sensory detail in [0, 1].
    setting_specificity : float
        Spatial and setting specificity in [0, 1].
    imageable_action : float
        Concreteness of represented bodily actions in [0, 1].
    evidence_passages : tuple[str, ...]
        Short passages judged especially imageable, with supporting spans.
    """

    lexical_concreteness: float = 0.0
    sensory_detail: float = 0.0
    setting_specificity: float = 0.0
    imageable_action: float = 0.0
    evidence_passages: tuple[str, ...] = ()


# --------------------------------------------------------------------------- #
# 3. Affective dynamics
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class CharacterEmotionLink:
    """A character-attributed emotional cue.

    Parameters
    ----------
    character : str
        Character the emotion is attributed to.
    emotion : str
        Emotion label (free text).
    intensity : float
        Cue intensity in [0, 1].
    """

    character: str
    emotion: str
    intensity: float = 0.0


@dataclass(frozen=True, slots=True)
class AffectiveDynamics:
    """How the narrative organizes emotional information across time (family 3).

    Preserves an affective trajectory rather than a single mean sentiment.
    Provenance: SentiArt (valence / arousal / Emotion-Potential). Expected to
    relate to SWAS emotional engagement and secondarily attention.

    Parameters
    ----------
    valence_arc : tuple[float, ...]
        Per-scene valence in scene order.
    emotion_potential_arc : tuple[float, ...]
        Per-scene Emotion-Potential (arousal proxy) in scene order.
    emotional_peaks : int
        Count of scenes marked as emotional peaks (e.g. EP z-score > 2).
    character_emotion_links : tuple[CharacterEmotionLink, ...]
        Character-attributed emotional cues.
    """

    valence_arc: tuple[float, ...] = ()
    emotion_potential_arc: tuple[float, ...] = ()
    emotional_peaks: int = 0
    character_emotion_links: tuple[CharacterEmotionLink, ...] = ()


# --------------------------------------------------------------------------- #
# 4. Plot dynamics and attentional pull
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class PlotDynamics:
    """Event progression and attentional affordances (family 4).

    Textual affordances for sustained attention. Treated as an attentional
    affordance, not as a textual equivalent of the SWAS attention dimension.

    Parameters
    ----------
    eventfulness : float
        Event density / eventfulness in [0, 1].
    conflict_intensity : float
        Intensity of unresolved conflict in [0, 1].
    tension : float
        Tension or suspense in [0, 1].
    changes_in_stakes : float
        Degree of change in character goals or stakes in [0, 1].
    scene_progression : float
        Degree of scene progression in [0, 1].
    """

    eventfulness: float = 0.0
    conflict_intensity: float = 0.0
    tension: float = 0.0
    changes_in_stakes: float = 0.0
    scene_progression: float = 0.0


# --------------------------------------------------------------------------- #
# 5. Narrative coherence
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class NarrativeCoherence:
    """Whether an intelligible story model can be built and maintained (family 5).

    Distinct from realism: an impossible world may be highly coherent. Merges
    the former ``causal_clarity`` and narrative-consistency signals. Outputs
    carry evidence spans (``identified_gaps``) rather than only a global score.

    Parameters
    ----------
    causal_coherence : float
        Causal relations among events in [0, 1].
    motivation_consistency : float
        Continuity of character motives in [0, 1].
    temporal_spatial_continuity : float
        Temporal and spatial organization in [0, 1].
    world_rule_consistency : float
        Consistency of fictional-world rules in [0, 1].
    referential_continuity : float
        Referential continuity of characters and entities in [0, 1].
    identified_gaps : tuple[str, ...]
        Specific gaps or contradictions, with evidence spans.
    """

    causal_coherence: float = 0.0
    motivation_consistency: float = 0.0
    temporal_spatial_continuity: float = 0.0
    world_rule_consistency: float = 0.0
    referential_continuity: float = 0.0
    identified_gaps: tuple[str, ...] = ()


# --------------------------------------------------------------------------- #
# 6. Perceived-realism affordances
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class RealismAffordances:
    """Text-side cues for perceived realism (family 6).

    Perceived realism itself is a reader judgment returned at Layer 2
    (:class:`story2belief.readers.profile.PerceivedRealism`); this family holds
    only the text-side cues. Vera may be retained as an optional diagnostic for
    short event propositions, but does not produce the final realism score.

    Parameters
    ----------
    event_plausibility_cues : float
        Local event and reaction plausibility cues in [0, 1].
    psychological_plausibility_cues : float
        Psychologically understandable-motivation cues in [0, 1].
    experiential_recognisability_cues : float
        Evidence of recognisable human conflicts in [0, 1].
    consistency_evidence : tuple[str, ...]
        Consistency evidence produced by the coherence module.
    """

    event_plausibility_cues: float = 0.0
    psychological_plausibility_cues: float = 0.0
    experiential_recognisability_cues: float = 0.0
    consistency_evidence: tuple[str, ...] = ()


# --------------------------------------------------------------------------- #
# 7. Moral framing and propositions (separate from SWAS)
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class FoundationDistribution:
    """Moral-foundations distribution for a single proposition or text."""

    care_harm: float = 0.0
    fairness_cheating: float = 0.0
    loyalty_betrayal: float = 0.0
    authority_subversion: float = 0.0
    sanctity_degradation: float = 0.0


@dataclass(frozen=True, slots=True)
class MoralProposition:
    """One candidate moral proposition extracted from a text.

    ``char_interval`` is the source-grounded character span provided by
    ``langextract``; downstream Layer-3 justification-similarity is
    computed against this grounded passage rather than the whole story.
    """

    text: str
    foundations: FoundationDistribution = field(default_factory=FoundationDistribution)
    confidence: float = 0.0
    ambiguity: float = 0.0
    char_interval: CharInterval | None = None


@dataclass(frozen=True, slots=True)
class MoralFraming:
    """Values, judgments, and behavioural implications made available (family 7).

    Kept separate from the SWAS families and connected to moral uptake and
    transfer in Layer 3. Not an antecedent of any single SWAS dimension.

    Parameters
    ----------
    propositions : tuple[MoralProposition, ...]
        Multiple candidate moral propositions, each with a source span.
    foundation_profile : FoundationDistribution
        Text-level Moral-Foundations profile.
    explicitness : float
        Degree of moral explicitness in [0, 1] (varied in Experiment I).
    ambiguity : float
        Ambiguity or competition among propositions in [0, 1].
    source_passages : tuple[str, ...]
        Passages supporting the extracted propositions.
    """

    propositions: tuple[MoralProposition, ...] = ()
    foundation_profile: FoundationDistribution = field(
        default_factory=FoundationDistribution
    )
    explicitness: float = 0.0
    ambiguity: float = 0.0
    source_passages: tuple[str, ...] = ()


# --------------------------------------------------------------------------- #
# Character representation (evidence-backed Pseudo-Big Five)
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class TraitWithEvidence:
    """One inferred character trait with supporting textual evidence.

    Parameters
    ----------
    score : float
        Inferred trait score on a 1-7 scale.
    evidence : tuple[str, ...]
        Supporting passages (behaviour, speech, decisions, narratorial
        description) from which the score was inferred.
    """

    score: float = 4.0
    evidence: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class CharacterPseudoBig5:
    """Evidence-backed Pseudo-Big Five for a single character.

    ``emotional_stability`` is the exposed dimension (high = stable). Internally
    SentiArt is coded for neuroticism; the reversal is applied at this boundary
    (see ``configs/instruments/sentiart_big5_seeds.yaml`` and
    ``docs/09-reader-trait-schema.md``). Each dimension is a 1-7 score with
    supporting passages, since characters do not complete a validated
    questionnaire.
    """

    openness: TraitWithEvidence = field(default_factory=TraitWithEvidence)
    conscientiousness: TraitWithEvidence = field(default_factory=TraitWithEvidence)
    extraversion: TraitWithEvidence = field(default_factory=TraitWithEvidence)
    agreeableness: TraitWithEvidence = field(default_factory=TraitWithEvidence)
    emotional_stability: TraitWithEvidence = field(default_factory=TraitWithEvidence)


@dataclass(frozen=True, slots=True)
class CharacterProfile:
    """Operational representation of a single character's dispositions.

    The Pseudo-Big Five vector is the common low-dimensional space shared with
    reader profiles; reader-character similarity is computed from it in
    :mod:`story2belief.readers.similarity`. Traits are inferred only from
    behaviour, speech, decisions, and narratorial description.

    Parameters
    ----------
    name : str
        Canonical character name (BookNLP cluster head).
    pseudo_big5 : CharacterPseudoBig5
        Evidence-backed dispositional vector.
    salience : float
        Normalized mention salience in [0, 1].
    primary_goal : str
        The character's primary goal.
    secondary_goals : tuple[str, ...]
        Secondary goals.
    values : tuple[str, ...]
        Values expressed by the character.
    emotional_tendencies : tuple[str, ...]
        Characteristic emotional tendencies.
    """

    name: str
    pseudo_big5: CharacterPseudoBig5 = field(default_factory=CharacterPseudoBig5)
    salience: float = 0.0
    primary_goal: str = ""
    secondary_goals: tuple[str, ...] = ()
    values: tuple[str, ...] = ()
    emotional_tendencies: tuple[str, ...] = ()


# --------------------------------------------------------------------------- #
# Technical diagnostics and metadata
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class Diagnostics:
    """Technical diagnostics, not central theoretical features.

    Retained for QA but reviewed in context. NLI contradiction density in
    particular may flag temporal change, hypotheticals, multiple perspectives,
    or unreliable narration as contradictions even in coherent narratives.

    Parameters
    ----------
    coref_stability : float
        BookNLP cluster-mention consistency in [0, 1].
    contradiction_density : float
        DeBERTa-MNLI sliding-window contradictions per 100 sentence pairs.
    dialogue_share : float
        Fraction of tokens in dialogue, in [0, 1].
    """

    coref_stability: float = 0.0
    contradiction_density: float = 0.0
    dialogue_share: float = 0.0


@dataclass(frozen=True, slots=True)
class Metadata:
    """Bibliographic metadata (retained as metadata, not as features).

    Fiction/nonfiction status does not itself determine transportation and is
    stored here rather than as a ``factuality`` feature.

    Parameters
    ----------
    fiction_status : str
        E.g. ``"fiction"``, ``"nonfiction"``, ``"based_on_true_events"``.
    historical_period : str
        Free-text historical period.
    declared_true_events : bool
        Whether the text declares a basis in true events.
    """

    fiction_status: str = ""
    historical_period: str = ""
    declared_true_events: bool = False


@dataclass(frozen=True, slots=True)
class Provenance:
    """Reproducibility metadata attached to every record.

    ``tool_versions`` records the exact tagger versions so that runs can
    be compared across BookNLP / SentiArt / NLI upgrades. Keys used by the
    prototype: ``booknlp``, ``langextract``, ``sentiart_commit``,
    ``nli_model``, ``fasttext_vsm``. Vera is optional (diagnostic only).
    """

    prompt_versions: dict[str, str] = field(default_factory=dict)
    tool_versions: dict[str, str] = field(default_factory=dict)
    model_id: str = ""
    git_sha: str = ""
    created_at: str = ""


# --------------------------------------------------------------------------- #
# Top-level record
# --------------------------------------------------------------------------- #
@dataclass(frozen=True, slots=True)
class NarrativeFeatures:
    """Top-level structured representation of a single narrative.

    See ``docs/08-narrative-feature-schema.md`` for the JSON/YAML shape and
    ``docs/04-narrative-pipeline.md`` for the per-family tagger
    responsibilities.
    """

    text_id: str
    title: str
    genre: str
    language: str

    narrative_form: NarrativeForm = field(default_factory=NarrativeForm)
    imagery_affordances: ImageryAffordances = field(default_factory=ImageryAffordances)
    affective_dynamics: AffectiveDynamics = field(default_factory=AffectiveDynamics)
    plot_dynamics: PlotDynamics = field(default_factory=PlotDynamics)
    narrative_coherence: NarrativeCoherence = field(
        default_factory=NarrativeCoherence
    )
    realism_affordances: RealismAffordances = field(
        default_factory=RealismAffordances
    )
    moral_framing: MoralFraming = field(default_factory=MoralFraming)

    characters: tuple[CharacterProfile, ...] = ()

    diagnostics: Diagnostics = field(default_factory=Diagnostics)
    metadata: Metadata = field(default_factory=Metadata)
    provenance: Provenance = field(default_factory=Provenance)
