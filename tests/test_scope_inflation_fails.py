"""A surface with no scope declared fails the scope gate."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_scope_inflated_surface


def test_scope_inflation_fails():
    surface = make_scope_inflated_surface()
    receipt = validate(surface)
    assert not receipt.passed
    assert not receipt.checks["scope"]
    assert any("scope" in f.lower() for f in receipt.failures)
