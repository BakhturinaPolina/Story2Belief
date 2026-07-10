"""Moral-extraction pipeline (Hobson et al. style).

Implements the staged prompt sequence: summary -> protagonists -> tone ->
candidate morals -> behavioral lessons. Each stage is a separate prompt
with a versioned id, allowing later stages to inspect earlier ones.
"""

from __future__ import annotations

from story2belief.narrative.schema import MoralFraming


def extract_morals(text: str) -> MoralFraming:
    """Return the moral-framing features for a text.

    Allows multiple candidate propositions with confidence + ambiguity, rather
    than forcing a single canonical moral, plus a text-level foundation profile,
    moral explicitness, and supporting source passages.
    """
    raise NotImplementedError("moral_extraction.extract_morals is a stub.")
