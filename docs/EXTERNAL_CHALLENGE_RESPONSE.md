# External Challenge Response

## Challenge

A recent external challenge correctly separated admissibility calculation
from assumption validation.

The challenge observed that a validator which only checks structural properties
cannot distinguish between a structurally complete surface and a structurally complete
but content-incorrect surface. A system could be correctly enforcing the wrong surface
and the validator would not flag it.

## Response

This observation is correct and is the core invariant of this library.

The library does not claim to validate surface content. It claims only to validate
minimum structural evidence. The gap between structural validity and content correctness
is the seam this library makes inspectable — not a defect to be corrected.

## Encoding of the Challenge

The challenge is encoded in:

- `src/reference_surface_validation/adversarial.py` → `make_wrong_surface()`
- `tests/test_wrong_surface_enforced_correctly.py`
- `docs/ADVERSARIAL_TEST_PLAN.md` → the `test_wrong_surface_enforced_correctly` row
- `docs/PROBLEM_STATEMENT.md` → "What Structural Validation Can and Cannot Do"

## Conclusion

The challenge strengthened the design by clarifying what structural validation is for.
A passed receipt is not an assertion of correctness. It is an assertion that
minimum structural evidence was present at the time of validation.

Future versions may add content-level validation layers. Those would constitute
a separate concern and would require separate claim boundaries.
