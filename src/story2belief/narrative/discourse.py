"""Plot-dynamics and narrative-coherence features.

Computed via BookNLP event information plus an ``langextract`` prompt
(``prompts/narrative_features.prompt.md``) following Piper & Bagga (2024).
Splits the former eventfulness / conflict / causal-clarity family into
attentional affordances (:class:`PlotDynamics`) and intelligibility
(:class:`NarrativeCoherence`).
"""

from __future__ import annotations

from story2belief.narrative.schema import NarrativeCoherence, PlotDynamics


def extract_plot_dynamics(text: str) -> PlotDynamics:
    """Return the plot-dynamics (attentional-pull) features for a text."""
    raise NotImplementedError("discourse.extract_plot_dynamics is a stub.")


def extract_narrative_coherence(text: str) -> NarrativeCoherence:
    """Return the narrative-coherence features for a text.

    Reconstructs compact causal and motivational chains and identifies specific
    gaps or contradictions, emitting evidence spans rather than only a global
    coherence score.
    """
    raise NotImplementedError("discourse.extract_narrative_coherence is a stub.")
