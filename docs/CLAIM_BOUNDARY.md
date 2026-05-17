# Claim Boundary

This repository makes the following claims and no others.

## Claims Made

1. The eight gates in `gates.py` test minimum structural properties of a reference surface.
2. A `ValidationReceipt` with `passed=True` means all eight gates returned `True` for the given input.
3. The adversarial factories in `adversarial.py` reliably produce surfaces that fail specific gates.
4. The test suite confirms this behaviour under `pytest`.

## Claims Not Made

- That any reference surface validated by this library is correct.
- That any system using a validated reference surface is safe.
- That the eight gates are sufficient for any operational or regulatory purpose.
- That a passed receipt implies any level of certification, compliance, or legal assurance.
- That the library is production-ready for any deployment.
- That validated surfaces cannot fail in ways not covered by these gates.

## Versioning of This Boundary

This claim boundary applies to v0.1.0 only. Future versions may expand or refine the gates
and must update this document accordingly.
