# 04 — Narrative-analysis pipeline (Layer 1)

The narrative pipeline turns each text into a structured
`NarrativeFeatures` record (see
[`08-narrative-feature-schema.md`](08-narrative-feature-schema.md) for the
schema). It is **interpretable by design**: each feature has a clear
provenance (BookNLP, `langextract`, SentiArt, an NLI model, an LLM
prompt, or a hand-coded heuristic).

The prototype targets **English texts only**.

## Central distinction

> **Text features are potential antecedents of reading experience; SWAS
> dimensions are reader-response outcomes.**

The schema keeps these levels separate. SWAS measures attention, emotional
engagement, mental imagery, and transportation; it is not a taxonomy of textual
properties. The feature-to-SWAS links below are therefore **validation
hypotheses**, not predetermined scoring rules. Reader-relative constructs
(sympathy, empathy, perceived similarity, character alignment, perceived
realism) are returned at Layer 2, not extracted here.

## Feature families

The narrative pipeline emits **six absorption-relevant text-feature families**
followed by a separate **moral-framing family**. It uses three complementary
primary taggers plus a small set of supporting models. Tools are **not
substitutes**:

- **BookNLP** is deterministic and cheap; it handles the "who/what is
  mentioned, who said what, where, when" layer.
- **`langextract`** is LLM-driven with source grounding; it handles
  the semantic / interpretive features (focalization, interiority, goals,
  morals, causal / motivational chains) and returns evidence spans.
- **SentiArt** computes valence / arousal / Emotion-Potential at word,
  scene, and story level, plus the evidence-backed character Pseudo-Big Five.

| # | Feature family | Primary tagger | Operationalization | Output fields | Main SWAS relationship |
|---|---|---|---|---|---|
| 1 | **Narrative perspective and character access** | `langextract` + BookNLP | Scene-level focalization + focalizing character; degree of interiority; protagonist salience; goal clarity; speaker-attribution stability. | `narrative_form.*` | Emotional engagement |
| 2 | **Imagery affordances** | Brysbaert norms + `langextract` + BookNLP supersense | Lexical concreteness + sensory-detail density + setting specificity + imageable action, with evidence passages. | `imagery_affordances.*` | Mental imagery |
| 3 | **Affective dynamics** | **SentiArt** | Scene-level valence and Emotion-Potential arcs; emotional peaks; character-linked emotional cues. | `affective_dynamics.*` | Emotional engagement (+ attention) |
| 4 | **Plot dynamics and attentional pull** | **BookNLP** events + `langextract` | Eventfulness; conflict intensity; tension/suspense; changes in stakes; scene progression. | `plot_dynamics.*` | Attention |
| 5 | **Narrative coherence** | **BookNLP coref** + `langextract` | Causal + motivational coherence; temporal/spatial continuity; world-rule consistency; referential continuity; identified gaps (evidence spans). | `narrative_coherence.*` | Transportation; attention |
| 6 | **Perceived-realism affordances** (text cues) | `langextract` (+ optional **Vera**) | Local event/reaction plausibility cues; psychologically understandable motivation; recognisable human conflicts; consistency evidence from family #5. | `realism_affordances.*` | Transportation; emotional engagement |
| 7 | **Moral framing + MFT** (separate from SWAS) | **`langextract`** with Hobson-style staged prompts | Multiple candidate propositions with `char_interval`; text-level foundation profile; moral explicitness; ambiguity; source passages. | `moral_framing.*` | Moral uptake (not SWAS) |

### Character representation (shared with reader profiles)

The evidence-backed character Pseudo-Big Five is produced by SentiArt seed-word
projection with an LLM fallback that returns supporting passages:

| Component | Primary tagger | Operationalization | Output fields |
|---|---|---|---|
| **Character Pseudo-Big Five** (Jacobs 2019) | **SentiArt** seed-word projection; LLM fallback | Per-character 1-7 scores with evidence; `emotional_stability` exposed (SentiArt neuroticism reversed at the boundary). | `characters[*].pseudo_big5.{openness,…,emotional_stability}.{score, evidence}` |
| **Character goals / values / tendencies** | `langextract` | Inferred from behaviour, speech, decisions, narratorial description. | `characters[*].{primary_goal, secondary_goals, values, emotional_tendencies}` |

The same compact trait space is used for reader profiles, giving a transparent,
experimentally controllable estimate of reader–character similarity (see
[`09-reader-trait-schema.md`](09-reader-trait-schema.md)). Because these scores
are inferred rather than obtained through validated self-report, they are
**Pseudo**-Big Five and supported by textual evidence. Their role is not to
determine identification automatically, but to provide a structural predictor of
perceived similarity, character alignment, emotional engagement, and moral
uptake.

### Technical diagnostics and metadata

- **Diagnostics** (`diagnostics.*`): coref stability, NLI contradiction density,
  dialogue share. Reviewed in context; the DeBERTa-v3-MNLI check remains an
  optional flagging mechanism, since NLI can mislabel temporal change,
  hypotheticals, multiple perspectives, or unreliable narration.
- **Metadata** (`metadata.*`): fiction/nonfiction status, historical period,
  declared basis in true events. Presence of real people/places does **not**
  establish factuality, so there is no `factuality` feature.
- **Removed as core features**: Cho five-dimension verisimilitude,
  `identifiable_character_density`, WikiData factuality, genre-corpus typicality,
  named-place density, and a general automatic `realism` score. Perceived realism
  is returned as a reader judgment at Layer 2.

### Feature-to-SWAS validation hypotheses

```text
narrative_form (character access) → emotional engagement → character alignment → transportation / moral uptake
imagery_affordances               → mental imagery       → transportation
plot_dynamics                     → attention            → transportation
narrative_coherence + realism     → transportation
affective_dynamics                → emotional engagement (+ attention)
moral_framing + absorption + alignment → moral uptake → transfer to new dilemmas
```

### Optional HF enrichments (secondary signals)

The following models can augment Layer-1 features, but do not replace the
primary taggers above:

- **`Mitchins/deberta-v3-s-plot-arc-classifier`** (4-class arc type) —
  enriches character-level arc structure for families #3 and #6, especially
  when converting extracted character evidence into compact arc labels.
- **`Mitchins/deberta-v3-xs-plot-arc-classifier`** (binary arc strength) —
  optional fast pre-filter for character candidates before deeper extraction.
- **`Mitchins/literary-tone-classifier-v0.1`** (5-tone profile) — optional
  categorical emotional-style layer that complements SentiArt's continuous
  valence/arousal/EP signals in family #7.
- **`Mitchins/deberta-literary-sophistication-xs`** (style sophistication) —
  Year-1+ style/foregrounding proxy; not required for the prototype.

Integration guardrails:

- Treat HF model-card metrics as self-reported until local validation on the
  prototype texts and a small manually checked sample.
- Pin exact model revisions in `provenance.tool_versions` before reporting
  reproducible experiments.
- Keep these outputs as optional fields or diagnostic features until they show
  incremental value over existing Layer-1 signals.

## Why `langextract` rather than hand-rolled LLM calls

Four properties we would otherwise have to reinvent:

1. **Source grounding by construction.** Every extracted entity carries
   a `char_interval`. For moral propositions this is critical: Layer 3's
   justification-embedding similarity can be computed against the
   grounded supporting passage rather than the whole story.
2. **Few-shot schema enforcement** via controlled generation (Gemini)
   or JSON mode (OpenAI). Failures become explicit alignment warnings,
   not silent garbage.
3. **Multi-pass + chunking + parallelism** out of the box.
4. **Interactive HTML viz** (`lx.visualize`) for prototype QA.

See [`12-tools-and-resources.md`](12-tools-and-resources.md) for repo
links and pinned versions.

## Development status

The [schema](../src/story2belief/narrative/schema.py) and [extraction examples](../src/story2belief/prompts/moral_extraction.examples.py) are available. The tool integrations and end-to-end pipeline remain under development.

[Human validation](18-validation-plan.md) · [Documentation](README.md)
