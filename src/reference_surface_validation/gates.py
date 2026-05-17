"""Individual validation gate functions.

Each gate tests one structural property of a reference surface.
Gates return (passed: bool, reason: str).
"""

from datetime import date
from .models import ReferenceSurface


def gate_external_maintainer(surface: ReferenceSurface) -> tuple[bool, str]:
    if not surface.external_maintainer:
        return False, "No external maintainer declared"
    return True, "external_maintainer present"


def gate_external_review(surface: ReferenceSurface) -> tuple[bool, str]:
    if not surface.external_reviewer:
        return False, "No external reviewer declared"
    if surface.last_reviewed is None:
        return False, "No last_reviewed date declared"
    age = (date.today() - surface.last_reviewed).days
    if age > surface.max_review_age_days:
        return False, f"Review is stale: {age} days old (max {surface.max_review_age_days})"
    return True, "external_review present and current"


def gate_falsifiability(surface: ReferenceSurface) -> tuple[bool, str]:
    if not surface.falsification_path:
        return False, "No falsification_path declared"
    return True, "falsification_path present"


def gate_versioning(surface: ReferenceSurface) -> tuple[bool, str]:
    if not surface.version or surface.version.strip() == "":
        return False, "Version is empty"
    return True, "version present"


def gate_incident_update_path(surface: ReferenceSurface) -> tuple[bool, str]:
    if not surface.incident_update_path:
        return False, "No incident_update_path declared"
    return True, "incident_update_path present"


def gate_runtime_separation(surface: ReferenceSurface) -> tuple[bool, str]:
    if surface.runtime_origin:
        return False, "Surface originated from the runtime it governs (self-reference)"
    return True, "surface is separate from governed runtime"


def gate_scope(surface: ReferenceSurface) -> tuple[bool, str]:
    if not surface.scope:
        return False, "No scope declared — surface has unbounded applicability"
    return True, "scope present"


def gate_claim_boundary(surface: ReferenceSurface) -> tuple[bool, str]:
    if not surface.claim_boundary:
        return False, "No claim_boundary declared"
    return True, "claim_boundary present"


ALL_GATES = [
    ("external_maintainer", gate_external_maintainer),
    ("external_review", gate_external_review),
    ("falsifiability", gate_falsifiability),
    ("versioning", gate_versioning),
    ("incident_update_path", gate_incident_update_path),
    ("runtime_separation", gate_runtime_separation),
    ("scope", gate_scope),
    ("claim_boundary", gate_claim_boundary),
]
