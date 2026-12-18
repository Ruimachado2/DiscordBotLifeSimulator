"""
The words cards use to ask what happened earlier in the life
(see engine/past.py): groups of outcomes, named the way a writer thinks.

An outcome is one of the six texts of an option (critical_failure,
failure, mild_failure, mild_success, success, critical_success) or one of
these groups.
"""

from .constants import (
    CRITICAL_FAILURE,
    CRITICAL_SUCCESS,
    HIGH_FAILURE,
    HIGH_SUCCESS,
    MILD_FAILURE,
    MILD_SUCCESS,
    OUTCOME_NAMES,
    OUTCOME_TEXTS,
)

# Each group as the levels it covers.
OUTCOME_GROUPS = {
    "any": [
        CRITICAL_FAILURE,
        HIGH_FAILURE,
        MILD_FAILURE,
        MILD_SUCCESS,
        HIGH_SUCCESS,
        CRITICAL_SUCCESS,
    ],
    "win": [MILD_SUCCESS, HIGH_SUCCESS, CRITICAL_SUCCESS],
    "big_win": [HIGH_SUCCESS, CRITICAL_SUCCESS],
    "loss": [CRITICAL_FAILURE, HIGH_FAILURE, MILD_FAILURE],
    "big_loss": [CRITICAL_FAILURE, HIGH_FAILURE],
}

# Every word a card may use for an outcome, as the names saved in the history.
OUTCOME_WORDS = {
    **{
        group: [OUTCOME_NAMES[level] for level in levels]
        for group, levels in OUTCOME_GROUPS.items()
    },
    **{text: [OUTCOME_NAMES[level]] for level, text in OUTCOME_TEXTS.items()},
}
