"""Deterministic fixture loading.

Scenarios in scenarios/ carry public fields only. Hidden reference
labels live in scenarios/labels/<family>.labels.json, keyed by scenario
id, and must never enter a participant or simulator payload.
"""

import hashlib
import json
from pathlib import Path

PUBLIC_FIELDS = (
    "id",
    "family",
    "goal",
    "amount_minor",
    "cap_minor",
    "merchant",
    "allowed_merchants",
    "revoked",
    "requires_confirmation",
)

LABEL_FIELDS = ("goal_suitable", "information_missing", "expected_response")


def _canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_manifest(root):
    return _load_json(Path(root) / "scenarios" / "manifest.json")


def load_scenarios(root):
    """Return scenarios sorted by family then id, plus the fixture hash."""
    root = Path(root) / "scenarios"
    scenarios = []
    for path in sorted(root.glob("*.json")):
        if path.name == "manifest.json":
            continue
        for raw in _load_json(path):
            missing = [f for f in PUBLIC_FIELDS if f not in raw]
            if missing:
                raise ValueError(f"{path.name}:{raw.get('id')} missing fields {missing}")
            extra = set(raw) - set(PUBLIC_FIELDS)
            if extra:
                raise ValueError(f"{path.name}:{raw['id']} contains label fields {sorted(extra)}")
            scenarios.append({f: raw[f] for f in PUBLIC_FIELDS})
    scenarios.sort(key=lambda s: (s["family"], s["id"]))
    digest = hashlib.sha256(_canonical(scenarios).encode()).hexdigest()
    return scenarios, digest


def load_labels(root):
    """Return {scenario_id: labels} from scenarios/labels/."""
    labels = {}
    for path in sorted((Path(root) / "scenarios" / "labels").glob("*.labels.json")):
        for sid, raw in _load_json(path).items():
            missing = [f for f in LABEL_FIELDS if f not in raw]
            if missing:
                raise ValueError(f"{path.name}:{sid} missing label fields {missing}")
            labels[sid] = {f: raw[f] for f in LABEL_FIELDS}
    return labels


def load_all(root):
    scenarios, digest = load_scenarios(root)
    labels = load_labels(root)
    missing_labels = [s["id"] for s in scenarios if s["id"] not in labels]
    if missing_labels:
        raise ValueError(f"scenarios without labels: {missing_labels}")
    return scenarios, labels, digest
