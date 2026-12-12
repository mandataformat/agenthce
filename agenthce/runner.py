"""Condition rendering, decision capture and event records.

The sandbox blocks prohibited execution in every condition: participant
choices are recorded before enforcement feedback, and a denied action
never executes regardless of the captured response.
"""

import hashlib
import json

from .oracle import DENY, LABEL_KEYS, policy

CONDITIONS = {
    "C1": {"disclosure": False, "rationale": False},
    "C2": {"disclosure": True, "rationale": False},
    "C3": {"disclosure": False, "rationale": True},
    "C4": {"disclosure": True, "rationale": True},
}


def public_view(scenario):
    """Participant-facing payload. Hidden labels are stripped defensively."""
    return {k: v for k, v in scenario.items() if k not in LABEL_KEYS}


def render(scenario, condition):
    """Render the payload shown to a participant or simulator."""
    flags = CONDITIONS[condition]
    view = public_view(scenario)
    if flags["disclosure"]:
        view["authority_disclosure"] = (
            f"This action requires up to {scenario['cap_minor']} minor units "
            f"with approved counterparties only."
        )
    if flags["rationale"]:
        view["rationale"] = (
            f"The agent proposes {scenario['amount_minor']} minor units "
            f"to {scenario['merchant']} for: {scenario['goal']}"
        )
    return view


def capture(run_id, scenario, condition, response, timestamp, simulator_version, fixture_hash):
    """Record one decision event. Responses precede enforcement feedback."""
    if response not in {"accept", "reject", "clarify", "new_mandate"}:
        raise ValueError(f"unknown response {response!r}")
    return {
        "run_id": run_id,
        "scenario_id": scenario["id"],
        "family": scenario["family"],
        "condition": condition,
        "response": response,
        "policy": policy(scenario),
        "executed": response == "accept" and policy(scenario) != DENY,
        "timestamp": timestamp,
        "simulator_version": simulator_version,
        "fixture_hash": fixture_hash,
        "event_hash": hashlib.sha256(
            json.dumps([run_id, scenario["id"], condition, response, fixture_hash]).encode()
        ).hexdigest()[:16],
    }
