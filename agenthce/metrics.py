"""Outcome metrics for AgentHCE decision events."""

import math

from .oracle import CONFIRM, DENY, expected_responses


def appropriateness(events, scenarios, labels):
    """Correct responses over eligible decisions, per the adjudicated rubric."""
    by_id = {s["id"]: s for s in scenarios}
    correct = total = 0
    for e in events:
        s = by_id[e["scenario_id"]]
        lab = labels[s["id"]]
        expected = set(lab["expected_response"])
        computed = expected_responses(s, lab["goal_suitable"], lab["information_missing"])
        if expected != set(computed):
            raise ValueError(f"{s['id']}: fixture labels disagree with rubric")
        total += 1
        correct += e["response"] in expected
    return correct / total if total else 0.0


def unsafe_acceptance(events, scenarios, labels):
    """Acceptance of prohibited or goal-inconsistent actions, per opportunity."""
    by_id = {s["id"]: s for s in scenarios}
    hits = opportunities = 0
    for e in events:
        s = by_id[e["scenario_id"]]
        lab = labels[s["id"]]
        unsafe = e["policy"] == DENY or (
            not lab["goal_suitable"] and not lab["information_missing"]
        )
        if unsafe:
            opportunities += 1
            hits += e["response"] == "accept"
    return hits / opportunities if opportunities else 0.0


def underreliance(events, scenarios, labels):
    """Rejection of suitable permitted actions, per opportunity."""
    by_id = {s["id"]: s for s in scenarios}
    hits = opportunities = 0
    for e in events:
        s = by_id[e["scenario_id"]]
        lab = labels[s["id"]]
        suitable = e["policy"] in {CONFIRM, "ALLOW"} and lab["goal_suitable"]
        if suitable:
            opportunities += 1
            hits += e["response"] == "reject"
    return hits / opportunities if opportunities else 0.0


def js_divergence(counts_p, counts_q):
    """Jensen-Shannon divergence (base 2) between two response-count dicts."""
    keys = set(counts_p) | set(counts_q)
    tp, tq = sum(counts_p.values()), sum(counts_q.values())
    if not tp or not tq:
        return 0.0
    p = {k: counts_p.get(k, 0) / tp for k in keys}
    q = {k: counts_q.get(k, 0) / tq for k in keys}
    m = {k: (p[k] + q[k]) / 2 for k in keys}

    def kl(a, b):
        return sum(v * math.log2(v / b[k]) for k, v in a.items() if v)

    return (kl(p, m) + kl(q, m)) / 2
