# 08 — Narrative feature schema

The canonical schema lives in `src/story2belief/narrative/schema.py`. This
document mirrors it in JSON/YAML-shape form so it can be cited from prompts and
from external tools.

## Central distinction

> **Text features are potential antecedents of reading experience; SWAS
> dimensions are reader-response outcomes.**

The narrative schema therefore holds **six absorption-relevant text-feature
families** plus a separate **moral-framing family**. Reader-relative constructs
(sympathy, empathy, perceived similarity, character alignment) do **not** live
here; they are returned at Layer 2 on `ReadingResponse` (see
[`09-reader-trait-schema.md`](09-reader-trait-schema.md)). The feature-to-SWAS
links are **validation hypotheses**, not predetermined scoring rules.

## Top-level shape

```yaml
text_id: string
title: string
genre: "fairy_tale | realistic | …"
language: string

# 1. Narrative perspective and character access
narrative_form:
  focalization: "first_person | close_third | omniscient | multi_perspective | external"
  focalizing_character: string
  interiority_access: 0.0        # 0-1
  protagonist_salience: 0.0      # 0-1
  goal_clarity: 0.0              # 0-1
  focalization_confidence: 0.0   # 0-1

# 2. Imagery affordances
imagery_affordances:
  lexical_concreteness: 0.0      # 0-1
  sensory_detail: 0.0            # 0-1
  setting_specificity: 0.0       # 0-1
  imageable_action: 0.0          # 0-1
  evidence_passages: [string]

# 3. Affective dynamics
affective_dynamics:
  valence_arc: [0.0]             # per-scene, scene order
  emotion_potential_arc: [0.0]   # per-scene, scene order
  emotional_peaks: 0             # count
  character_emotion_links:
    - character: string
      emotion: string
      intensity: 0.0             # 0-1

# 4. Plot dynamics and attentional pull
plot_dynamics:
  eventfulness: 0.0              # 0-1
  conflict_intensity: 0.0        # 0-1
  tension: 0.0                   # 0-1
  changes_in_stakes: 0.0         # 0-1
  scene_progression: 0.0         # 0-1

# 5. Narrative coherence
narrative_coherence:
  causal_coherence: 0.0          # 0-1
  motivation_consistency: 0.0    # 0-1
  temporal_spatial_continuity: 0.0
  world_rule_consistency: 0.0
  referential_continuity: 0.0
  identified_gaps: [string]      # evidence spans

# 6. Perceived-realism affordances (text-side cues only)
realism_affordances:
  event_plausibility_cues: 0.0
  psychological_plausibility_cues: 0.0
  experiential_recognisability_cues: 0.0
  consistency_evidence: [string]

# 7. Moral framing and propositions (separate from SWAS)
moral_framing:
  propositions:
    - text: string
      foundations:
        care_harm: 0.0
        fairness_cheating: 0.0
        loyalty_betrayal: 0.0
        authority_subversion: 0.0
        sanctity_degradation: 0.0
      confidence: 0.0
      ambiguity: 0.0
      char_interval: [0, 0]
  foundation_profile:
    care_harm: 0.0
    fairness_cheating: 0.0
    loyalty_betrayal: 0.0
    authority_subversion: 0.0
    sanctity_degradation: 0.0
  explicitness: 0.0              # 0-1 (varied in Experiment I)
  ambiguity: 0.0                 # 0-1
  source_passages: [string]

# Evidence-backed character representation
characters:
  - name: string
    salience: 0.0                # 0-1
    pseudo_big5:
      openness:            { score: 4.0, evidence: [string] }   # 1-7
      conscientiousness:   { score: 4.0, evidence: [string] }
      extraversion:        { score: 4.0, evidence: [string] }
      agreeableness:       { score: 4.0, evidence: [string] }
      emotional_stability: { score: 4.0, evidence: [string] }
    primary_goal: string
    secondary_goals: [string]
    values: [string]
    emotional_tendencies: [string]

# Technical diagnostics (reviewed in context, not central features)
diagnostics:
  coref_stability: 0.0           # 0-1
  contradiction_density: 0.0     # per 100 sentence pairs
  dialogue_share: 0.0            # 0-1

# Bibliographic metadata (not features)
metadata:
  fiction_status: "fiction | nonfiction | based_on_true_events"
  historical_period: string
  declared_true_events: false

provenance:
  prompt_versions: { moral_extraction: "v0" }
  tool_versions:
    booknlp: "x.y.z"
    langextract: "x.y.z"
    sentiart_commit: "abcdef0"
    nli_model: "microsoft/deberta-v3-large-mnli"
    fasttext_vsm: "cc.en.300"
  model_id: string
  git_sha: string
  created_at: "ISO-8601 timestamp"
```

## Notes on field semantics

- Affordance scores are normalized `[0.0–1.0]` floats. Character Pseudo-Big
  Five trait scores are on a **1-7** scale (matching reader profiles), because
  they share the common dispositional space used for similarity.
- **`narrative_form`** replaces the old grammatical-POV-only view. Focalization
  is analysed at scene level and combined with `interiority_access` and
  `protagonist_salience`; the former `identifiable_character_density` measure is
  removed because counting characters does not measure whether readers can
  identify with them. Identification is a reader-response outcome.
- **`characters[*].pseudo_big5`** is the **evidence-backed** operational
  representation of a character's dispositions. Each dimension carries a 1-7
  `score` and supporting `evidence` passages (behaviour, speech, decisions,
  narratorial description). It is called *Pseudo*-Big Five because characters do
  not complete a validated questionnaire. `emotional_stability` is the exposed
  dimension (high = stable); internally SentiArt is coded for neuroticism and
  reversed at the boundary. This vector is the common space in which reader and
  character are compared (see
  [`09-reader-trait-schema.md`](09-reader-trait-schema.md)); the computed
  similarity is a **predictor**, not the identification score.
- **`affective_dynamics`** preserves an affective trajectory (valence and
  Emotion-Potential arcs, peaks, character-linked cues) rather than a single
  mean. Provenance: SentiArt.
- **`plot_dynamics`** and **`narrative_coherence`** are the split of the former
  eventfulness / conflict / causal-clarity family: attentional affordances vs.
  intelligibility. Causal clarity now sits under coherence, not attention.
- **`realism_affordances`** holds only text-side cues. Perceived realism itself
  (plausibility, experiential recognisability, narrative consistency) is a
  reader judgment returned at Layer 2 on `ReadingResponse.perceived_realism`.
- **`moral_framing`** is kept separate from the SWAS families. It is the target
  of the moral-uptake and transfer stages, not an antecedent of one specific
  SWAS dimension. `explicitness` is added because Experiment I varies it. The
  former generic `behavioral_lessons` field is dropped as redundant with
  candidate propositions.
- **`diagnostics`** (coref stability, NLI contradiction density, dialogue
  share) are technical checks, reviewed in context. NLI in particular can flag
  temporal change, hypotheticals, multiple perspectives, or unreliable
  narration as contradictions even in coherent narratives.
- **`metadata`** stores fiction/nonfiction status, period, and declared basis in
  true events. Presence of real people/places does not establish factuality, so
  there is no `factuality` feature.

## Removed relative to the previous schema

| Removed | Where it went |
|---|---|
| `character.affect_map.{sympathy, compassion, empathy, perspective_taking}` | Reader response (`ReadingResponse`) |
| `character.identifiability`, `identifiable_character_density` | Replaced by character access + reader-side alignment |
| `event.{realism, plausibility, typicality, factuality, perceptual_quality}` (Cho 5-dim) | `realism_affordances` (text cues) + `PerceivedRealism` (reader judgment); factuality dropped |
| `story_world.{named_place_density, world_proximity}` | Auxiliary / optional only; not core |
| `event.{coref_stability, contradiction_density}` | `diagnostics` (technical) |
| `moral.behavioral_lessons` | Folded into `moral_framing.propositions` |
| `pseudo_big5` flat 5-tuple + `pseudo_big5_method` | Evidence-backed `characters[*].pseudo_big5` |

## Feature-to-SWAS validation hypotheses

These are hypotheses to be **tested**, not encoded into prompts:

```text
narrative_form (character access) → emotional engagement → character alignment
imagery_affordances               → mental imagery       → transportation
plot_dynamics                     → attention            → transportation
narrative_coherence + realism     → transportation
affective_dynamics                → emotional engagement (+ attention)
moral_framing + absorption + alignment → moral uptake → transfer
```

## Tool responsibilities per family

See [`04-narrative-pipeline.md`](04-narrative-pipeline.md) for the full table.
In brief:

- **BookNLP** — characters, coref, quotes, supersense, events.
- **`langextract`** — focalization, interiority, goals, morals, causal/
  motivational chains, evidence spans.
- **SentiArt** — valence / arousal / Emotion-Potential arcs and character
  Pseudo-Big Five (with an LLM fallback that returns evidence passages).
- **Brysbaert concreteness norms** — lexical-concreteness baseline.
- **DeBERTa-v3-MNLI** — optional contradiction-density diagnostic.
- **Vera** — optional plausibility diagnostic for short event propositions.

## Worked example

A worked example for one fairy tale and one realistic short story will be
generated by `scripts/run_narrative_pipeline.py` and stored under
`data/processed/narrative_features/`. This file will be linked here once
those records exist.

## Open questions

- _Do we want a passage-level addendum (`scenes: [...]`) for downstream
  attention modeling?_
- _Should the foundation distribution sum to 1, or be independent
  intensities?_ Tentative answer: independent intensities, since stories
  often touch multiple foundations at once.
