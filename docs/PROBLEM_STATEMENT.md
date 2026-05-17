# Problem Statement

## The Core Problem

A system can correctly enforce the wrong surface.

Correct enforcement is not sufficient for correct outcomes.
The reference surface itself must carry minimum structural evidence
that it is externally maintained, reviewable, falsifiable, and scoped.

Without that evidence, enforcement accuracy is irrelevant to trustworthiness.

## What Structural Validation Can and Cannot Do

### Can detect

- Missing external maintainer declaration
- Missing or stale external review
- No falsification path
- No version information
- No incident update path
- Self-referential origin (surface came from the runtime it governs)
- Undeclared or unbounded scope
- No claim boundary

### Cannot detect

- Whether the surface content is correct
- Whether the external maintainer is credible
- Whether the review was conducted rigorously
- Whether the scope is appropriate for a given decision
- Whether the claim boundary is honest
- Whether the falsification path is usable in practice

## The Seam

The gap between structural validity and content correctness is the seam
this library makes inspectable. v0.1 does not close the seam. It exposes it.
