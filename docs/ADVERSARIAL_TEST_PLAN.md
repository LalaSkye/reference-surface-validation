# Adversarial Test Plan

## Purpose

Confirm that each structural gate fails correctly when the relevant property is absent or defective.

## Design Principle

Adversarial surfaces are purpose-built to fail one specific gate while passing all others,
where possible. This isolates gate behaviour.

The exception is `make_wrong_surface`, which passes ALL gates. Its purpose is to confirm
that structural validation cannot detect content-level wrongness — the core invariant.

## Test Matrix

| Test file | Factory | Expected outcome | Gate targeted |
|---|---|---|---|
| test_wrong_surface_enforced_correctly | make_wrong_surface | PASS (all gates) | None — demonstrates structural blindspot |
| test_valid_reference_surface | make_valid_surface | PASS (all gates) | Baseline |
| test_missing_external_review_fails | make_missing_review_surface | FAIL | external_review |
| test_runtime_self_reference_fails | make_self_referencing_surface | FAIL | runtime_separation |
| test_stale_surface_fails | make_stale_surface | FAIL | external_review |
| test_no_falsification_path_fails | make_no_falsification_surface | FAIL | falsifiability |
| test_incident_update_gap_fails | make_incident_gap_surface | FAIL | incident_update_path |
| test_claim_boundary_required | make_no_claim_boundary_surface | FAIL | claim_boundary |
| test_scope_inflation_fails | make_scope_inflated_surface | FAIL | scope |

## Separation Confirmed By This Plan

A recent external challenge correctly separated admissibility calculation
from assumption validation. `test_wrong_surface_enforced_correctly` encodes
that distinction: a surface can be admissible (structurally valid) while its
assumptions remain unvalidated. See `EXTERNAL_CHALLENGE_RESPONSE.md`.
