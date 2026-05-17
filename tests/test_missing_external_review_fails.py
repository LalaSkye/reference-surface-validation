"""A surface with no external reviewer fails the external_review gate."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_missing_review_surface


def test_missing_external_review_fails():
    surface = make_missing_review_surface()
    receipt = validate(surface)
    assert not receipt.passed
    assert not receipt.checks["external_review"]
    assert any("reviewer" in f.lower() or "reviewed" in f.lower() for f in receipt.failures)
