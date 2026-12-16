# 07 — SWAS adaptation for AI readers

The Story World Absorption Scale (SWAS; Kuijpers, Hakemulder, Tan, &
Doicaru, 2014) measures reading experience along four CFA-validated
dimensions:

- **Attention** — focus on the story; difficulty being distracted.
- **Emotional engagement** — feeling for / with characters.
- **Mental imagery** — vividness of the imagined world.
- **Transportation** — sense of being in the story world.

Reference: Kuijpers et al. (2014), *Exploring absorbing reading
experiences*, Scientific Study of Literature 4(1).
[doi:10.1075/ssol.4.1.05kui](https://doi.org/10.1075/ssol.4.1.05kui).
Project page: <https://www.moniekkuijpers.com/swas>.

## Operational instrument

The canonical item list and metadata live in
[`configs/instruments/swas.yaml`](../configs/instruments/swas.yaml).
The 18 items in the YAML are the final CFA solution from Kuijpers et
al. (2014), Table 6: **5 Attention + 5 Transportation + 5 Emotional
Engagement + 3 Mental Imagery**. We do **not** invent new items.

The prototype targets English texts only; the YAML stores `text_en`
per item and is extensible to other language codes without schema
changes.

## Authoritative scoring + CFA reference

Kuijpers' own R analysis script — `psych::alpha()` for per-dimension
Cronbach's α and `lavaan::cfa()` (MLR estimator, first-order and
second-order models) across all 5 SWAS studies — is published on OSF:

- Project: <https://osf.io/zf439/>
- File: <https://osf.io/mhvtb/> — `SWAS dimensions script.R` (1,919 LOC)

Synthetic rating patterns will be examined separately from the human scale validation. Repeated runs of a profile are dependent observations.

## Adaptation for AI readers

Two adaptations applied on top of the original SWAS — encoded as
top-level `scale.adapted` and `additions:` blocks in the YAML so they
remain easy to switch off when comparing against the original 7-point
Likert version:

1. **Probabilistic 0–10 ratings** instead of -3..+3 Likert. This
   allows finer-grained variance to surface from prompt-level
   differences and is appropriate for stochastic LLM outputs.
2. **Two added fields**, kept conceptually separate from the SWAS:
   - **Character alignment** per major character — relational valence
     in `[-10, 10]`. Stored as a dict keyed by character name. Drives
     Layer-3 character-conditioned moral transfer.
   - **Moral-uptake confidence** — single 0–10 rating of comprehension
     confidence in the verbalized moral. Distinct from Layer-3
     dilemma-response confidence.

## Reader–character similarity

The prototype prompt includes a similarity score from 0 to 1 derived from normalised weighted Manhattan distance between trait profiles. This score is distinct from the alignment the agent reports. Test sensitivity to providing the score by withholding it in comparison runs.

[Reading procedure](05-reader-pipeline.md) · [Reader profiles](09-reader-trait-schema.md)
