"""A surface with no incident update path fails the incident_update_path gate."""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_incident_gap_surface


def test_incident_update_gap_fails():
    surface = make_incident_gap_surface()
    receipt = validate(surface)
    assert not receipt.passed
    assert not receipt.checks["incident_update_path"]
