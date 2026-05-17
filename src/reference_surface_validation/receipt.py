"""Receipt formatting and export."""

import json
from .models import ValidationReceipt


def to_dict(receipt: ValidationReceipt) -> dict:
    return {
        "surface": receipt.surface_name,
        "passed": receipt.passed,
        "checks": receipt.checks,
        "failures": receipt.failures,
    }


def to_json(receipt: ValidationReceipt, indent: int = 2) -> str:
    return json.dumps(to_dict(receipt), indent=indent)


def to_text(receipt: ValidationReceipt) -> str:
    return str(receipt)
