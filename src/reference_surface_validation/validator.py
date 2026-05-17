"""Main validation entry point."""

from .gates import ALL_GATES
from .models import ReferenceSurface, ValidationReceipt


def validate(surface: ReferenceSurface) -> ValidationReceipt:
    """Run all gates against a reference surface.

    Returns a ValidationReceipt. A passed receipt means only that minimum
    structural checks passed — not that the surface content is correct.
    """
    checks: dict[str, bool] = {}
    failures: list[str] = []

    for name, gate_fn in ALL_GATES:
        passed, reason = gate_fn(surface)
        checks[name] = passed
        if not passed:
            failures.append(reason)

    overall = len(failures) == 0
    return ValidationReceipt(
        surface_name=surface.name,
        passed=overall,
        checks=checks,
        failures=failures,
    )
