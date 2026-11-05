"""The run lifecycle as a pure, total transition table (D41-09..D41-12).

The table is keyed `(from_state, to_state)`, where the event is "enter <to_state>" (D41-12): a
pair is legal exactly when it is written in `LEGAL_TRANSITIONS`, and every other ordered pair of
the nine states is illegal. The current state is never stored; it is a fold over the ordered,
write-once tuple of entered states, starting at RECEIVED (D41-11). There is no status field.

BLOCKED and FAILED split at consumption (D41-10, start ruling Q10): BLOCKED may be entered only
before the authorization is consumed (from RECEIVED, VALIDATED or AUTHORIZED), and FAILED only
after it (from CONSUMED, ACQUIRING or EVALUATING). SEALED, BLOCKED and FAILED are final.

This module writes nothing and reads nothing. It imports only `__future__` and `typing`.
"""

from __future__ import annotations

from typing import Final

RECEIVED: Final[str] = "RECEIVED"
VALIDATED: Final[str] = "VALIDATED"
AUTHORIZED: Final[str] = "AUTHORIZED"
CONSUMED: Final[str] = "CONSUMED"
ACQUIRING: Final[str] = "ACQUIRING"
EVALUATING: Final[str] = "EVALUATING"
SEALED: Final[str] = "SEALED"
BLOCKED: Final[str] = "BLOCKED"
FAILED: Final[str] = "FAILED"

STATES: Final[tuple[str, ...]] = (
    RECEIVED,
    VALIDATED,
    AUTHORIZED,
    CONSUMED,
    ACQUIRING,
    EVALUATING,
    SEALED,
    BLOCKED,
    FAILED,
)

FINAL_STATES: Final[frozenset[str]] = frozenset({SEALED, BLOCKED, FAILED})

# Written out by hand, twelve pairs, no loop or comprehension (Pitfall 3): a generated table would
# let the totality test pass vacuously against its own generator.
LEGAL_TRANSITIONS: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        (RECEIVED, VALIDATED),
        (VALIDATED, AUTHORIZED),
        (AUTHORIZED, CONSUMED),
        (CONSUMED, ACQUIRING),
        (ACQUIRING, EVALUATING),
        (EVALUATING, SEALED),
        (RECEIVED, BLOCKED),
        (VALIDATED, BLOCKED),
        (AUTHORIZED, BLOCKED),
        (CONSUMED, FAILED),
        (ACQUIRING, FAILED),
        (EVALUATING, FAILED),
    }
)


def is_legal(from_state: str, to_state: str) -> bool:
    """True exactly when entering `to_state` from `from_state` is a ruled transition.

    A non-str state is never legal, so the predicate is total and never raises (IN41-03).
    """
    return (
        type(from_state) is str
        and type(to_state) is str
        and (from_state, to_state) in LEGAL_TRANSITIONS
    )


def derive_state(entered: tuple[str, ...]) -> str | None:
    """Fold the ordered entered states from RECEIVED; None the moment any step is not legal.

    A list is a caller error (a store must hand over an immutable tuple) and raises TypeError.
    Unknown strings and non-strings are simply not legal steps, so they refuse the derivation.
    RECEIVED is the implicit start and is never itself an entered state (IN41-04).
    """
    if type(entered) is not tuple:
        raise TypeError("entered states must be a tuple")
    current = RECEIVED
    for step in entered:
        if type(step) is not str or not is_legal(current, step):
            return None
        current = step
    return current
