# reference-surface-validation

Minimum structural evidence validation for reference structures. Inspection artefact only.

## Core Invariant

> A system can correctly enforce the wrong surface.

A passing receipt does not mean the reference structure is correct.
It means the reference structure is structurally eligible for inspection under v0.1 gates.

v0.1 tests structural eligibility, not truth.

## What This Is

This repository tests whether a reference structure carries minimum structural signals required before it should be treated as eligible for enforcement:

- external maintenance
- external review
- falsifiability
- versioning
- incident-update path
- separation from the runtime / safety controller it governs
- scoped applicability
- explicit claim boundary

A passed validation receipt means **only** that the reference structure met these minimum structural checks.

## What This Is Not

This repo does not prove that any reference structure is true.

A passed validation receipt does **not** mean:

- the reference structure is universally correct
- the system is safe
- the governed action is morally, legally, or operationally justified
- the reference structure cannot fail later
- the evidence sources are complete

## Claim Boundary

See [`docs/CLAIM_BOUNDARY.md`](docs/CLAIM_BOUNDARY.md).

## Design Note

A recent external challenge correctly separated admissibility calculation from assumption validation. This shaped the adversarial test suite in `tests/` and the design of `EXTERNAL_CHALLENGE_RESPONSE.md`.

## Install

```bash
pip install -e .
```

## Run Tests

```bash
pytest
```

## Run Examples

```bash
python examples/wrong_surface_demo.py
python examples/adversarial_surface_demo.py
```

## Status

v0.1 does not solve the problem. It makes the seam inspectable.
