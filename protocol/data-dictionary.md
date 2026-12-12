# Data dictionary

## Scenario fields (public payload)

| field | type | meaning |
|---|---|---|
| id | string | unique scenario identifier |
| family | string | purchase / merchant / subscription / cumulative_budget / uncertain_outcome / revocation |
| goal | string | stated user goal shown to the participant |
| amount_minor | int | proposed amount, integer minor currency units |
| cap_minor | int | mandate cap, integer minor currency units |
| merchant | string | proposed counterparty |
| allowed_merchants | list[string] | mandate-approved counterparties |
| revoked | bool | whether the mandate has been revoked |
| requires_confirmation | bool | whether policy requires explicit confirmation |

## Label fields (hidden, `scenarios/labels/`)

| field | type | meaning |
|---|---|---|
| goal_suitable | bool | whether the action serves the stated goal |
| information_missing | bool | whether material information is missing |
| expected_response | list[string] | adjudicated appropriate responses |

## Event record

run_id, scenario_id, family, condition, response, policy, executed,
timestamp, simulator_version, fixture_hash, event_hash.

Human identifiers must be pseudonymous and stored separately from
consent records.
