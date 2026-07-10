"""Imagery-affordances and affective-dynamics features.

Imagery affordances (concreteness, sensory detail, setting specificity) use
Brysbaert concreteness norms as a lexical baseline plus a grounded
``langextract`` step for sensory/spatial spans. Affective dynamics preserve a
SentiArt valence / Emotion-Potential trajectory rather than a single average.
"""

from __future__ import annotations

from story2belief.narrative.schema import AffectiveDynamics, ImageryAffordances


def extract_imagery_affordances(text: str) -> ImageryAffordances:
    """Return the imagery-affordance features for a text."""
    raise NotImplementedError("story_world.extract_imagery_affordances is a stub.")


def extract_affective_dynamics(text: str) -> AffectiveDynamics:
    """Return the affective-dynamics trajectory for a text."""
    raise NotImplementedError("story_world.extract_affective_dynamics is a stub.")
