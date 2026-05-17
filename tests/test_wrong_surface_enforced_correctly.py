"""Core invariant test: a system can correctly enforce the wrong surface.

The wrong surface is structurally valid. It passes all gates.
This test confirms the validator does not and cannot detect content wrongness.
"""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_wrong_surface


def test_wrong_surface_passes_structural_validation():
    surface = make_wrong_surface()
    receipt = validate(surface)
    assert receipt.passed, (
        "Wrong surface should pass structural gates — "
        "structural validation cannot detect content-level wrongness"
    )
