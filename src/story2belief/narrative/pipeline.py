"""Layer 1 orchestration: text -> NarrativeFeatures."""

from __future__ import annotations

from story2belief.narrative.schema import NarrativeFeatures


def run(text_id: str, text: str, *, language: str = "en") -> NarrativeFeatures:
    """Run the full narrative-analysis pipeline on a single text.

    Composes the family extractors into a single record:
    :func:`narrative.characters.extract_narrative_form` and
    :func:`narrative.characters.extract_characters`,
    :func:`narrative.story_world.extract_imagery_affordances` and
    :func:`narrative.story_world.extract_affective_dynamics`,
    :func:`narrative.discourse.extract_plot_dynamics` and
    :func:`narrative.discourse.extract_narrative_coherence`, and
    :func:`narrative.moral_extraction.extract_morals`.
    """
    raise NotImplementedError("narrative.pipeline.run is a stub.")
