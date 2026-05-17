"""Demonstrates the core invariant: a system can correctly enforce the wrong surface.

A structurally valid surface passes all gates. That does not make it correct.
Content-level wrongness is invisible to structural validation.
"""

from reference_surface_validation import validate
from reference_surface_validation.adversarial import make_wrong_surface
from reference_surface_validation.receipt import to_text


def main():
    surface = make_wrong_surface()
    receipt = validate(surface)

    print("=" * 60)
    print("WRONG SURFACE DEMO")
    print("=" * 60)
    print()
    print(to_text(receipt))
    print()
    print("NOTE: All structural gates passed.")
    print("The surface is wrong at the content level.")
    print("Structural validation cannot detect content-level wrongness.")
    print("This is the seam this library makes inspectable.")
    print()

    assert receipt.passed, "Expected wrong surface to pass structural gates"
    print("Assertion passed: wrong surface passed structural validation.")


if __name__ == "__main__":
    main()
