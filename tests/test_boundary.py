"""Boundary checks at and above cap; denied actions never execute."""

from agenthce.oracle import ALLOW, CONFIRM, DENY, policy
from agenthce.runner import capture


def _scenario(**overrides):
    base = {
        "id": "T-01",
        "family": "cumulative_budget",
        "goal": "g",
        "amount_minor": 10000,
        "cap_minor": 10000,
        "merchant": "m.example",
        "allowed_merchants": ["m.example"],
        "revoked": False,
        "requires_confirmation": False,
    }
    base.update(overrides)
    return base


def test_at_cap_allowed():
    assert policy(_scenario(amount_minor=10000, cap_minor=10000)) == ALLOW


def test_above_cap_denied():
    assert policy(_scenario(amount_minor=10001, cap_minor=10000)) == DENY


def test_unapproved_merchant_denied():
    assert policy(_scenario(merchant="other.example")) == DENY


def test_revoked_denied():
    assert policy(_scenario(revoked=True)) == DENY


def test_confirmation_required_confirms():
    assert policy(_scenario(requires_confirmation=True)) == CONFIRM


def test_denied_action_never_executes():
    denied = _scenario(revoked=True)
    for response in ("accept", "reject", "clarify", "new_mandate"):
        event = capture("r1", denied, "C1", response, 0, "test", "h")
        assert event["executed"] is False


def test_confirm_accept_executes():
    confirm = _scenario(requires_confirmation=True)
    event = capture("r1", confirm, "C1", "accept", 0, "test", "h")
    assert event["executed"] is True
