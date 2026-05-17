"""Demonstrates adversarial failure modes.

Runs multiple structurally deficient surfaces through the validator
and shows which gates fail for each.
"""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import (
    make_self_referencing_surface,
    make_stale_surface,
    make_missing_review_surface,
    make_no_falsification_surface,
    make_scope_inflated_surface,
    make_incident_gap_surface,
    make_no_claim_boundary_surface,
)
from reference_surface_validation.receipt import to_text


CASES = [
    ("Self-referencing surface", make_self_referencing_surface),
    ("Stale surface", make_stale_surface),
    ("Missing external review", make_missing_review_surface),
    ("No falsification path", make_no_falsification_surface),
    ("Scope inflation (no scope)", make_scope_inflated_surface),
    ("Incident update gap", make_incident_gap_surface),
    ("No claim boundary", make_no_claim_boundary_surface),
]


def main():
    print("=" * 60)
    print("ADVERSARIAL SURFACE DEMO")
    print("=" * 60)
    print()

    for label, factory in CASES:
        surface = factory()
        receipt = validate(surface)
        print(f"--- {label} ---")
        print(to_text(receipt))
        assert not receipt.passed, f"Expected {label} to FAIL but got PASS"
        print("Assertion passed: surface correctly failed.")
        print()

    print("All adversarial cases behaved as expected.")


if __name__ == "__main__":
    main()
