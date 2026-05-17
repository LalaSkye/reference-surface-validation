"""A surface with no falsification path fails the falsifiability gate."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_no_falsification_surface


def test_no_falsification_path_fails():
    surface = make_no_falsification_surface()
    receipt = validate(surface)
    assert not receipt.passed
    assert not receipt.checks["falsifiability"]
    assert any("falsification" in f.lower() for f in receipt.failures)
