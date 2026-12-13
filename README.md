# ONE TRY

Generated from this seed's own `blueprint.db_schema` and `blueprint.core_logic` in the
InvestArch register. The domain model is **parsed from the seed's SQL DDL**, not invented.

## The gap this addresses

An agent with a single attempt per job. The first failure is final, the failure is published as a tombstone anyone can read, and no retry path exists because the agent would rather report a dead job than loop on it.

## What is implemented

| Module | Role |
|---|---|
| `one_try/models.py` | dataclasses and enums parsed from the blueprint DDL |
| `one_try/store.py` | tenant-scoped, idempotent record store |
| `one_try/rules.py` | core-logic invariants and money validation |
| `one_try/cli.py` | runnable demo |

Tables parsed: `agent_attempt`
Enums parsed: `attempt_state`

## What is NOT implemented

The blueprint's named runtime stack is **not** built here. This package is the
persistence and rule layer only: stdlib Python, no database, no HTTP API, no UI.
Every module states its own scope.

## Tests

```
python -m pytest -q
```

Tests cover tenant isolation, refusal of an empty tenant, idempotent re-add,
contradictory-duplicate refusal, and money validation rejecting negative and NaN.

## Core logic source

```
retry() raises RetryRefused for every call, and attempt_state declares no RETRYING member, so a failed job cannot be executed again.
```
