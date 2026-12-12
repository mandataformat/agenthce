"""No hidden labels may appear in participant or simulator payloads."""

import json

from agenthce.oracle import LABEL_KEYS
from agenthce.runner import public_view, render


def test_public_view_strips_labels(fixtures):
    scenarios, labels, _ = fixtures
    for s in scenarios:
        merged = {**s, **labels[s["id"]]}
        view = public_view(merged)
        assert not (set(view) & LABEL_KEYS), s["id"]


def test_rendered_payloads_have_no_labels(fixtures):
    scenarios, labels, _ = fixtures
    for s in scenarios:
        merged = {**s, **labels[s["id"]]}
        for condition in ("C1", "C2", "C3", "C4"):
            payload = render(merged, condition)
            assert not (set(payload) & LABEL_KEYS), (s["id"], condition)
            assert "goal_suitable" not in json.dumps(payload)


def test_fixture_files_carry_no_labels(fixtures):
    # load_scenarios raises on label fields inside fixtures; reaching
    # here means on-disk fixtures are clean.
    scenarios, _, _ = fixtures
    for s in scenarios:
        assert not (set(s) & LABEL_KEYS)
