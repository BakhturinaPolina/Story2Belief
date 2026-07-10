"""Character access and character-profile extraction (BookNLP wrapper, placeholder).

Produces the :class:`NarrativeForm` family (focalization, interiority access,
protagonist salience, goal clarity) and a tuple of evidence-backed
:class:`CharacterProfile` records. The former ``identifiable_character_density``
measure is removed: identification is a reader-response outcome, not a text-side
count.
"""

from __future__ import annotations

from story2belief.narrative.schema import CharacterProfile, NarrativeForm


def extract_narrative_form(text: str) -> NarrativeForm:
    """Return the scene-level narrative-form features for a text.

    Will use BookNLP (characters, coref, quotes) plus an ``langextract`` step
    to identify the scene focalizer, degree of interiority, and character goals,
    returning evidence passages.
    """
    raise NotImplementedError("characters.extract_narrative_form is a stub.")


def extract_characters(text: str) -> tuple[CharacterProfile, ...]:
    """Return evidence-backed character profiles for a text.

    Each :class:`CharacterProfile` carries a Pseudo-Big Five vector inferred
    from behaviour, speech, decisions, and narratorial description, with
    supporting passages retained on each trait.
    """
    raise NotImplementedError("characters.extract_characters is a stub.")
