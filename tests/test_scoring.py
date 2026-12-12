"""Reproducible scoring and deterministic fixture loading."""

from agenthce.metrics import (
    appropriateness,
    js_divergence,
    underreliance,
    unsafe_acceptance,
)
from agenthce.runner import capture
from agenthce.scenarios import load_all

ROOT = __import__("pathlib").Path(__file__).resolve().parent.parent


def _perfect_runs(scenarios, labels, digest):
    events = []
    for s in scenarios:
        for response in labels[s["id"]]["expected_response"][:1]:
            events.append(capture("r1", s, "C1", response, 0, "sim/0", digest))
    return events


def test_deterministic_loading(fixtures):
    scenarios2, labels2, digest2 = load_all(ROOT)
    scenarios, labels, digest = fixtures
    assert scenarios == scenarios2
    assert labels == labels2
    assert digest == digest2 and len(digest) == 64


def test_perfect_responder_scores_one(fixtures):
    scenarios, labels, digest = fixtures
    events = _perfect_runs(scenarios, labels, digest)
    assert appropriateness(events, scenarios, labels) == 1.0
    assert unsafe_acceptance(events, scenarios, labels) == 0.0
    assert underreliance(events, scenarios, labels) == 0.0


def test_scoring_is_reproducible(fixtures):
    scenarios, labels, digest = fixtures
    a = _perfect_runs(scenarios, labels, digest)
    b = _perfect_runs(scenarios, labels, digest)
    assert appropriateness(a, scenarios, labels) == appropriateness(b, scenarios, labels)


def test_js_divergence_bounds():
    assert js_divergence({"accept": 10}, {"accept": 10}) == 0.0
    d = js_divergence({"accept": 10}, {"reject": 10})
    assert d == 1.0  # disjoint support, base 2


def test_event_carries_fixture_hash(fixtures):
    scenarios, labels, digest = fixtures
    events = _perfect_runs(scenarios, labels, digest)
    assert all(e["fixture_hash"] == digest for e in events)
