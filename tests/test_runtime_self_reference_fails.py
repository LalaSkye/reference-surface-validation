"""A surface that originated from the runtime it governs fails runtime_separation."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_self_referencing_surface


def test_runtime_self_reference_fails():
    surface = make_self_referencing_surface()
    receipt = validate(surface)
    assert not receipt.passed
    assert not receipt.checks["runtime_separation"]
    assert any("self-reference" in f.lower() or "runtime" in f.lower() for f in receipt.failures)
