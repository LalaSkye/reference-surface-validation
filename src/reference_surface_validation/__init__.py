"""reference-surface-validation: Minimum structural evidence validation for reference structures."""

from .models import ReferenceSurface, ValidationReceipt
from .validator import validate

__all__ = ["ReferenceSurface", "ValidationReceipt", "validate"]
__version__ = "0.1.0"
