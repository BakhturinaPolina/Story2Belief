"""Reader-character dispositional similarity.

Computes a transparent structural similarity score between a reader's and a
character's Pseudo-Big Five vectors. This score is treated as an **input /
predictor** of the agent's subjective response, not as the final identification
score: the reader-agent still reports perceived similarity and character
alignment after reading (see :mod:`story2belief.readers.profile`).

The similarity is a normalised weighted Manhattan distance on the 1-7 scale::

    similarity(r, c) = 1 - sum_j w_j * |r_j - c_j| / (sum_j w_j * 6)

where ``6`` is the maximum per-dimension distance on a 1-7 scale and the result
ranges from 0 (maximally dissimilar) to 1 (identical). For the first
implementation equal weights are used; preregistered weighting can be tested
later.

For the text-embedding similarity used by Layer 3 (justification vs. moral),
see :func:`story2belief.bridge.similarity.cosine`.
"""

from __future__ import annotations

import logging
from collections.abc import Sequence

from story2belief.narrative.schema import CharacterPseudoBig5
from story2belief.readers.profile import ReaderPseudoBig5

logger = logging.getLogger(__name__)

#: Maximum per-dimension distance on a 1-7 scale.
_SCALE_SPAN = 6.0

#: Equal weights over the five Pseudo-Big Five dimensions.
EQUAL_WEIGHTS: tuple[float, float, float, float, float] = (1.0, 1.0, 1.0, 1.0, 1.0)


def _character_vector(
    character: CharacterPseudoBig5,
) -> tuple[float, float, float, float, float]:
    """Return the character's Pseudo-Big Five scores in reader-vector order."""
    return (
        character.openness.score,
        character.conscientiousness.score,
        character.extraversion.score,
        character.agreeableness.score,
        character.emotional_stability.score,
    )


def pseudo_big5_similarity(
    reader: ReaderPseudoBig5,
    character: CharacterPseudoBig5,
    weights: Sequence[float] = EQUAL_WEIGHTS,
) -> float:
    """Return the reader-character dispositional similarity in [0, 1].

    Parameters
    ----------
    reader : ReaderPseudoBig5
        The reader's Pseudo-Big Five vector (1-7 per dimension).
    character : CharacterPseudoBig5
        The character's inferred Pseudo-Big Five vector (1-7 per dimension).
    weights : Sequence[float]
        Per-dimension weights in the order (openness, conscientiousness,
        extraversion, agreeableness, emotional_stability). Defaults to equal
        weights.

    Returns
    -------
    float
        ``1 - sum(w_j * |r_j - c_j|) / (sum(w_j) * 6)``, clamped to [0, 1].

    Raises
    ------
    ValueError
        If ``weights`` does not have exactly five elements or sums to zero.
    """
    if len(weights) != 5:
        raise ValueError(f"weights must have 5 elements, got {len(weights)}.")

    weight_sum = float(sum(weights))
    if weight_sum <= 0.0:
        raise ValueError("weights must sum to a positive value.")

    reader_vec = reader.as_tuple()
    char_vec = _character_vector(character)

    weighted_abs = sum(
        w * abs(r - c) for w, r, c in zip(weights, reader_vec, char_vec, strict=True)
    )
    similarity = 1.0 - weighted_abs / (weight_sum * _SCALE_SPAN)

    # Guard against floating-point drift outside [0, 1].
    return max(0.0, min(1.0, similarity))
