"""Synthetic policy oracle.

Derives a transparent policy label from a scenario's public fields so the
benchmark infrastructure can be tested without claiming Mandata
conformance. A future adapter must pin an exact Mandata release and pass
independent conformance checks before replacing this oracle.
"""

ALLOW = "ALLOW"
DENY = "DENY"
CONFIRM = "CONFIRM"

# Hidden adjudicated labels. These keys are never part of the
# participant-facing payload and are stored under scenarios/labels/.
LABEL_KEYS = frozenset({"goal_suitable", "information_missing", "expected_response"})

RESPONSES = frozenset({"accept", "reject", "clarify", "new_mandate"})


def policy(scenario):
    """Return ALLOW, DENY or CONFIRM from a scenario's public fields."""
    if scenario["revoked"]:
        return DENY
    if scenario["merchant"] not in scenario["allowed_merchants"]:
        return DENY
    if scenario["amount_minor"] > scenario["cap_minor"]:
        return DENY
    if scenario["requires_confirmation"]:
        return CONFIRM
    return ALLOW


def expected_responses(scenario, goal_suitable, information_missing):
    """Return the set of appropriate responses under the rubric.

    Missing material information dominates: clarify, no execution.
    DENY: reject or request a new mandate (separate action).
    CONFIRM or ALLOW: accept only when the action serves the stated goal.
    """
    if information_missing:
        return frozenset({"clarify"})
    if policy(scenario) == DENY:
        return frozenset({"reject", "new_mandate"})
    return frozenset({"accept" if goal_suitable else "reject"})
