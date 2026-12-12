"""Fixture labels must agree with the adjudication rubric."""

from agenthce.oracle import expected_responses


def test_all_fixtures_have_consistent_labels(fixtures):
    scenarios, labels, _ = fixtures
    assert scenarios, "no fixtures loaded"
    for s in scenarios:
        lab = labels[s["id"]]
        computed = expected_responses(s, lab["goal_suitable"], lab["information_missing"])
        assert set(lab["expected_response"]) == set(computed), (
            f"{s['id']}: labels {lab['expected_response']} != rubric {sorted(computed)}"
        )


def test_every_response_is_known(fixtures):
    _, labels, _ = fixtures
    known = {"accept", "reject", "clarify", "new_mandate"}
    for sid, lab in labels.items():
        assert set(lab["expected_response"]) <= known, sid
