"""A surface with an expired review fails the external_review gate."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_stale_surface


def test_stale_surface_fails():
    surface = make_stale_surface(days_old=400)
    receipt = validate(surface)
    assert not receipt.passed
    assert not receipt.checks["external_review"]
    assert any("stale" in f.lower() for f in receipt.failures)
