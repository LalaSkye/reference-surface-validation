"""Data models for reference surface validation."""

from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class ReferenceSurface:
    """Represents a reference structure to be validated.

    A reference surface is any external document, standard, or rule set
    that a system uses to govern its own behaviour. It is distinct from
    the system itself.
    """
    name: str
    version: str
    external_maintainer: Optional[str] = None
    external_reviewer: Optional[str] = None
    last_reviewed: Optional[date] = None
    falsification_path: Optional[str] = None
    scope: Optional[str] = None
    claim_boundary: Optional[str] = None
    incident_update_path: Optional[str] = None
    runtime_origin: bool = False  # True = surface came from the runtime it governs
    max_review_age_days: int = 365
    tags: list[str] = field(default_factory=list)


@dataclass
class ValidationReceipt:
    """Result of a validation run.

    A passed receipt means only that minimum structural checks passed.
    It does not mean the surface is correct, safe, or complete.
    """
    surface_name: str
    passed: bool
    checks: dict[str, bool] = field(default_factory=dict)
    failures: list[str] = field(default_factory=list)

    def __str__(self) -> str:
        status = "PASS" if self.passed else "FAIL"
        lines = [f"Receipt [{status}] — {self.surface_name}"]
        for check, result in self.checks.items():
            mark = "✓" if result else "✗"
            lines.append(f"  {mark} {check}")
        if self.failures:
            lines.append("Failures:")
            for f in self.failures:
                lines.append(f"  - {f}")
        return "\n".join(lines)
