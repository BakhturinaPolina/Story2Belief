# 11 — Data sources

This file inventories the texts and corpora used across the project,
licensing notes, and where each one lives on disk.

## Planned sample

Approximately ten original English prose works will be used to develop the pipeline and validate candidate interpretations. After fixing the procedure, the target main corpus is approximately 100 works stratified by period, form, length and canonical persistence. Use the local registry in `configs/narrative_corpus.yaml` for rights-cleared texts.

## Dilemma corpora (Layer 3 input)

| Resource | Use | Notes |
|----------|-----|-------|
| **MoralStory / STORAL** | Stories paired with annotated morals | Code: <https://github.com/thu-coai/MoralStory> |
| **Moral Stories** | Situated moral narratives with norms / intents / actions / outcomes | Code: <https://github.com/demelin/moral_stories> |
| **llm-story-morals** | Prompts + codebooks for moral extraction | Code: <https://github.com/davidghobson1/llm-story-morals> |

These corpora live under `data/external/<corpus>/` after the download
script fetches them. They are gitignored.

## Validation references

- **SWAS** (Kuijpers et al.) — instrument used as the structural basis
  for the agent self-report. Free for research use with citation.
  <https://www.moniekkuijpers.com/swas>.

## Narrative-Discourse prompt provenance

For reproducible narrative-feature annotation based on the Narrative-Discourse
paper:

- Prompt frame is stored as
  `src/story2belief/prompts/narrative_feature_ordinal.prompt.md`
  (`prompt_id: narrative_feature_ordinal.v1`).
- Feature statements (Table 1, 16 features including honeypot) are stored as
  `configs/narrative_discourse_features.yaml`.
- Runs should persist outputs using the project naming pattern:
  `{text_id}__narrative_feature_scores__v0.json`.

## Comparisons

Select factual passages with comparable moral content. Include no-story trials and morally unrelated dilemmas. See [experimental design](14-experiments.md).
