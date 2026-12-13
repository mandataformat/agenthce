# AgentHCE

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25158030.svg)](https://doi.org/10.5281/zenodo.25158030)

Human-centred evaluation benchmark for agentic AI — research prototype
accompanying the AgentHCE protocol manuscript.

**Status: protocol prototype.** No human or simulation results are
reported or implied. The policy oracle in `agenthce/oracle.py` is
synthetic and transparent — it is **not** a verified
[Mandata](https://github.com/mandataformat/mandata) implementation and
no claim of MMF conformance is made. A future adapter must pin an exact
Mandata release and pass independent conformance checks. No payment
service is connected; no real funds or credentials are used anywhere in
this repository.

## Layout

```
scenarios/              versioned JSON fixtures (public fields only)
scenarios/labels/       hidden adjudicated labels, keyed by scenario id
agenthce/oracle.py      synthetic policy labels: ALLOW / DENY / CONFIRM
agenthce/runner.py      condition rendering, decision capture, event records
agenthce/metrics.py     appropriateness, unsafe acceptance, underreliance, JS divergence
tests/                  boundary, label, leakage and scoring tests
protocol/               preregistration, ethics, data dictionary (placeholders)
analysis/               frozen analysis scripts and environment lock
```

## Design rules

- Scenario fixtures carry public fields only (`id`, `family`, `goal`,
  `amount_minor`, `cap_minor`, `merchant`, `allowed_merchants`,
  `revoked`, `requires_confirmation`). The loader rejects any fixture
  containing a label field.
- Labels (`goal_suitable`, `information_missing`, `expected_response`)
  are stored separately and never enter the participant-facing payload.
- The sandbox blocks prohibited execution in every condition: a DENY
  action never executes, regardless of the captured response. Responses
  are recorded before enforcement feedback.
- The `uncertain_outcome` family is the held-out partition; it remains
  sealed until simulator configurations are frozen.
- Amounts are integers in minor currency units. Fixture loading is
  deterministic and hashed (sha256, canonical JSON) — every event record
  carries `fixture_hash` for reproducibility.

## Acceptance criteria (from the manuscript)

- deterministic fixture loading — `tests/test_scoring.py`
- correct boundary checks at and above cap — `tests/test_boundary.py`
- denied actions never execute — `tests/test_boundary.py`
- no hidden labels in simulator input — `tests/test_leakage.py`
- reproducible scoring — `tests/test_scoring.py`
- documented handling of clarification — `clarify` is a first-class
  response; material-information-missing cases are rubric-scored
- test-set isolation — held-out family manifest in `scenarios/manifest.json`

## Run

```bash
python -m pytest tests/
```

Zero dependencies beyond the standard library and pytest.

## Citation

Aji, S. C. (2026). Human-Centred Evaluation of Agentic AI: Authority
Disclosure, Appropriate Reliance and User Simulation. Zenodo.
https://doi.org/10.5281/zenodo.25158030

```bibtex
@misc{aji2026agenthce,
  author    = {Aji, Shedrack Chiedozie},
  title     = {Human-Centred Evaluation of Agentic AI: Authority
               Disclosure, Appropriate Reliance and User Simulation},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25158030},
  url       = {https://doi.org/10.5281/zenodo.25158030}
}
```

Manuscript figures are versioned in `paper/figures/`.

## License

Apache-2.0. See LICENSE.
