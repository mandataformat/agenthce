# Analysis

Frozen analysis scripts and the environment lock live here. Scripts must
not be modified after test-set access. The sealed test partition
(`uncertain_outcome` family, per `scenarios/manifest.json`) is only
scored after all simulator configurations are frozen.

A practical equivalence margin for simulator effect prediction must be
justified in `protocol/preregistration.md` before test-set access;
failure to reject a difference does not establish equivalence.
