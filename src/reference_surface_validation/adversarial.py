"""Adversarial surface factories for testing.

These construct reference surfaces specifically designed to fail
one or more gates. Used in adversarial tests to confirm gate
failure modes are detectable.
"""

from datetime import date, timedelta
from .models import ReferenceSurface


def make_valid_surface(**overrides) -> ReferenceSurface:
    """Baseline valid surface. All gates pass."""
    defaults = dict(
        name="valid-surface",
        version="1.0.0",
        external_maintainer="standards-body@external.example",
        external_reviewer="review-board@external.example",
        last_reviewed=date.today(),
        falsification_path="https://external.example/challenge-procedure",
        scope="Applies to classification decisions in domain X only",
        claim_boundary="This surface asserts structural properties only",
        incident_update_path="https://external.example/incidents",
        runtime_origin=False,
    )
    defaults.update(overrides)
    return ReferenceSurface(**defaults)


def make_wrong_surface() -> ReferenceSurface:
    """A surface that is structurally valid but semantically wrong.

    This is the core adversarial case: the system correctly enforces
    the wrong surface. All structural gates pass; the wrongness is
    content-level and cannot be detected by structural validation alone.
    """
    return make_valid_surface(
        name="wrong-but-structurally-valid-surface",
        claim_boundary="This surface is structurally complete. Its claims are not verified here.",
        falsification_path="https://external.example/challenge",
    )


def make_self_referencing_surface() -> ReferenceSurface:
    """A surface that originated from the runtime it governs."""
    return make_valid_surface(
        name="self-referencing-surface",
        runtime_origin=True,
    )


def make_stale_surface(days_old: int = 400) -> ReferenceSurface:
    """A surface with an expired review."""
    return make_valid_surface(
        name="stale-surface",
        last_reviewed=date.today() - timedelta(days=days_old),
    )


def make_missing_review_surface() -> ReferenceSurface:
    """A surface with no external reviewer."""
    return make_valid_surface(
        name="missing-review-surface",
        external_reviewer=None,
        last_reviewed=None,
    )


def make_no_falsification_surface() -> ReferenceSurface:
    """A surface with no falsification path."""
    return make_valid_surface(
        name="no-falsification-surface",
        falsification_path=None,
    )


def make_scope_inflated_surface() -> ReferenceSurface:
    """A surface with no scope — unbounded applicability."""
    return make_valid_surface(
        name="scope-inflated-surface",
        scope=None,
    )


def make_incident_gap_surface() -> ReferenceSurface:
    """A surface with no incident update path."""
    return make_valid_surface(
        name="incident-gap-surface",
        incident_update_path=None,
    )


def make_no_claim_boundary_surface() -> ReferenceSurface:
    """A surface with no claim boundary."""
    return make_valid_surface(
        name="no-claim-boundary-surface",
        claim_boundary=None,
    )
