"""A structurally complete surface passes all gates."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_valid_surface


def test_valid_surface_passes_all_gates():
    surface = make_valid_surface()
    receipt = validate(surface)
    assert receipt.passed
    assert receipt.failures == []
    for name, result in receipt.checks.items():
        assert result, f"Gate '{name}' unexpectedly failed"
