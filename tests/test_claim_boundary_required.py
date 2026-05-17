"""A surface with no claim boundary fails the claim_boundary gate."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_no_claim_boundary_surface


def test_claim_boundary_required():
    surface = make_no_claim_boundary_surface()
    receipt = validate(surface)
    assert not receipt.passed
    assert not receipt.checks["claim_boundary"]
