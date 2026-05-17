# Failure Modes

Documented failure modes for each gate in `gates.py`.

## external_maintainer

- **Fails when**: `external_maintainer` is `None` or empty.
- **Does not detect**: whether the maintainer is reachable, credible, or active.

## external_review

- **Fails when**: `external_reviewer` is `None`, `last_reviewed` is `None`, or review age exceeds `max_review_age_days`.
- **Does not detect**: whether the review was rigorous or independent.

## falsifiability

- **Fails when**: `falsification_path` is `None` or empty.
- **Does not detect**: whether the path is usable, public, or governed.

## versioning

- **Fails when**: `version` is `None` or empty string.
- **Does not detect**: whether the version is semantically meaningful or tracked in a public registry.

## incident_update_path

- **Fails when**: `incident_update_path` is `None` or empty.
- **Does not detect**: whether the path leads to a live, maintained incident log.

## runtime_separation

- **Fails when**: `runtime_origin=True` — the surface originated from the system it governs.
- **Does not detect**: indirect self-reference (a third party that defers entirely to the runtime).

## scope

- **Fails when**: `scope` is `None` or empty.
- **Does not detect**: whether the declared scope is appropriate for the decision being governed.

## claim_boundary

- **Fails when**: `claim_boundary` is `None` or empty.
- **Does not detect**: whether the declared boundary is honest or complete.
