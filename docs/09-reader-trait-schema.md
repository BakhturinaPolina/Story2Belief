# 09 — Reader trait schema

The canonical schema lives in `src/story2belief/readers/profile.py`.

Computational reader-agents cannot be assigned the full biographical and
psychological complexity of human readers without making the simulation
difficult to control and interpret. The project therefore uses **compact,
theory-anchored reader profiles** with three roles kept distinct:

1. **Reader susceptibility traits** — how an agent tends to respond to
   narratives.
2. **Pseudo-Big Five traits** — a common low-dimensional space in which both
   readers and characters are represented and compared.
3. **Contextual variables** — familiarity and baseline moral profile.

> **Pseudo-Big Five is not intended as a complete simulation of personality; it
> is a controlled common coordinate system for readers and characters.**

Character alignment and perceived similarity remain **reader-response outputs**
(on `ReadingResponse`), not quantities mechanically determined by the Big Five
distance.

## Recommended reader profile

```yaml
reader_profile:
  narrative_susceptibility:
    transportability: 1-7
    empathy: 1-7
    need_for_cognition: 1-7
    need_for_affect: 1-7

  pseudo_big_five:
    openness: 1-7
    conscientiousness: 1-7
    extraversion: 1-7
    agreeableness: 1-7
    emotional_stability: 1-7

  contextual_variables:
    genre_familiarity: 1-7
    topic_familiarity: 1-7
    baseline_moral_profile: {}      # FoundationDistribution
    # Optional, retained for later factorial designs:
    sensation_seeking: 1-7 | null
    reading_exposure: 1-7 | null

  source_memory_decay: 0-1          # sleeper-effect parameter (Year 1)
```

## Narrative-susceptibility traits

| Trait | Range | Source | Why included |
|-------|-------|--------|--------------|
| `transportability` | 1–7 | Mazzocco et al. 2010 | van Laer meta-analysis ρ ≈ .30 with transportation — strongest reader-side moderator. |
| `empathy` (trait) | 1–7 | IRI / Thompson et al. 2018 | Independently predicts transportation across genres. |
| `need_for_cognition` | 1–7 | Zwarun & Hall 2012 | Cognitive-style variation even in affective contexts. |
| `need_for_affect` | 1–7 | Appel & Richter 2010 | Mediates persuasion via transportation. |

## Pseudo-Big Five (common dispositional space)

| Dimension | Range | Note |
|-----------|-------|------|
| `openness` | 1–7 | Shared with character `pseudo_big5`. |
| `conscientiousness` | 1–7 | |
| `extraversion` | 1–7 | |
| `agreeableness` | 1–7 | |
| `emotional_stability` | 1–7 | Exposed dimension (high = stable). Internal SentiArt coding is neuroticism; reversed at the boundary (`ES = 8 − N` on the 1-7 scale). |

Reader values are **assigned experimentally**; character values are **inferred
from the text** with supporting passages. The Big Five vector does not claim the
agent possesses a genuine human personality — it functions as a *parameterised
behavioural disposition* that constrains how the agent interprets characters and
situations.

## Contextual variables

| Variable | Range | Source | Note |
|----------|-------|--------|------|
| `genre_familiarity` | 1–7 | Green 2004; van Laer et al. 2014 | Split from the former `prior_familiarity`. |
| `topic_familiarity` | 1–7 | Green 2004; van Laer et al. 2014 | Split from the former `prior_familiarity`. |
| `baseline_moral_profile` | dict[5] | MFQ-style | Pre-existing moral profile for Layer-3 deltas. |
| `sensation_seeking` | 1–7 or null | Thompson et al. 2018 | **Optional**; independent transportation predictor. |
| `reading_exposure` | 1–7 or null | Author Recognition Test family | **Optional**; habitual exposure to literary fiction. |

### Changes relative to the previous schema

- **Scale** changed from 0–10 to **1–7** across the board.
- `prior_familiarity` → split into `genre_familiarity` + `topic_familiarity`.
- `sensation_seeking` and `reading_exposure` moved to **optional** contextual
  variables (they are not part of the core susceptibility set).
- Flat `pseudo_big5` tuple → structured `ReaderPseudoBig5` with
  `emotional_stability` (not `neuroticism`).
- Traits reorganized into three sub-groups instead of a flat 8-trait list.

## How to calculate reader–character similarity

A transparent structural similarity score between the reader and each major
character (implemented in `readers/similarity.py`):

$$
\text{similarity}(r,c) = 1 - \frac{\sum_{j=1}^{5} w_j\,|r_j - c_j|}{\sum_{j=1}^{5} w_j \times 6}
$$

where $r_j$ is the reader's trait score, $c_j$ is the character's inferred
score, $w_j$ is a per-trait weight, and $6$ is the maximum per-dimension
distance on the 1–7 scale. The result ranges from 0 to 1. For the first
implementation, **equal weights** are used; preregistered weighting can be
tested later.

This computed similarity is a **predictor**, not the final identification score.
The reader-agent still reports perceived similarity and character alignment
after reading, which lets the project test whether structural personality
similarity actually predicts the agent's subjective response:

```text
reader–character Pseudo-Big Five similarity
        ↓
perceived similarity
        ↓
character alignment / emotional engagement
        ↓
transportation and moral uptake
```

The similarity vector is passed into the SWAS-self-report prompt as a hint so
that character-alignment ratings are *informed by* but not *forced by* it
(Cohen et al. 2018; Ooms et al. 2019), and stored on `ReadingResponse`.

## Experimental designs the profile enables

Pseudo-Big Five profiles allow **controlled factorial or contrastive** reader
cohorts. Rather than a full five-dimensional factorial (unnecessarily large),
use:

1. average or neutral profiles;
2. theoretically meaningful extreme profiles (e.g. high vs. low openness,
   agreeableness, or emotional stability);
3. matched vs. mismatched reader–character pairs;
4. a limited Latin-hypercube or stratified sample over the trait space.

This is more reproducible than free-form personas such as "a shy, highly
educated young reader with a difficult family history."

## Computed at read-time (on `ReadingResponse`, not `ReaderProfile`)

- `character_similarity` — per-character structural Pseudo-Big Five similarity
  in [0, 1].
- `character_response.perceived_similarity` — agent-elicited per-character
  rating after reading (Ooms et al. 2019).
- `character_response.alignment` — agent-elicited per-character alignment.
- `perceived_realism` — three reader-judged dimensions (plausibility,
  experiential recognisability, narrative consistency).
- `moral_response` — interpreted proposition + uptake confidence.

We deliberately do **not** model demographic similarity slots: Cohen et al.
(2018) showed raw demographic match does not reliably increase identification or
persuasion. Perceived similarity, captured at read-time, does.

## Suggested exposé paragraphs

**State of the art.** Individual differences are essential to narrative
persuasion, but computational reader-agents cannot be assigned the full
biographical and psychological complexity of human readers without making the
simulation difficult to control and interpret. The project therefore uses
compact, theory-anchored reader profiles. Traits directly related to narrative
response — transportability, empathy, need for affect, and need for cognition —
represent differences in susceptibility to absorption and persuasion. A
secondary Pseudo-Big Five vector provides a common dispositional space for
representing both readers and literary characters. This makes it possible to
operationalise reader–character similarity without constructing elaborate
free-form personas whose many uncontrolled details could influence model
responses.

**Methods.** Each reader-agent and major literary character is represented
through a compact Pseudo-Big Five vector covering openness, conscientiousness,
extraversion, agreeableness, and emotional stability. Reader values are assigned
experimentally, whereas character values are inferred from behaviour, speech,
decisions, and narratorial description, with supporting textual passages
retained for validation. Distances between the two vectors provide a transparent
measure of dispositional similarity. This measure is treated as a predictor
rather than as identification itself: after reading, the agent separately
reports perceived similarity and character alignment. The design therefore
allows the project to test whether experimentally controlled reader–character
similarity contributes to emotional engagement, transportation, and moral uptake
while avoiding the instability of richly elaborated synthetic personas.

## Encoding choice

All scalar traits are **1–7 floats**. This is *theory-constrained synthetic
initialization*: we do not claim to mirror a real population, only to
demonstrate model tractability and causal structure.

## Sampling

`readers/cohort.py` samples from theory-constrained ranges and forces coverage
of extreme and matched/mismatched contrasts so that trait- and similarity-driven
differences are visible at small N (see `configs/reader_profiles.yaml`).

## Open questions

- _Should `baseline_moral_profile` be drawn jointly (clusters of liberal /
  conservative profiles) or independently?_
- _Which contrast pairs give the most informative small-N design — trait
  extremes, or matched vs. mismatched reader–character similarity?_
- _How do we represent the "Russian patriotic education" scenario for later
  years — as a covariate, a bias on baseline foundations, or a separate context
  object?_
