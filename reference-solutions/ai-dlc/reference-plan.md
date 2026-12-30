# Reference code-generation plan

This is a concise, student-readable reconstruction of the final revised plan from our actual AI-DLC code-generation discussion. Use it after attempting the plan yourself. Native framework metadata and approval records were not included in the uploaded source files.

1. Preserve the typed signature and docstring in the RED stub.
2. Validate both types explicitly as Python int (reject bool and all non-int types) and raise descriptive ValueError.
3. Validate positive total, nonnegative attended count, and attended <= total; raise ValueError for violations.
4. For valid inputs, return the exact inclusive comparison `4 * attended >= 3 * total`. It is mathematically equivalent to `attended / total >= 0.75` because total is positive, while avoiding floating-point rounding.
5. Review the docstring, minimality and readability. Run the independently approved tests without modifying any assertion.

The original plan was reviewed and revised: the first draft used division, then the plan used integer multiplication to preserve exact arithmetic. During closure, Kiro reported completed plan steps and a follow-up approval was needed when completion markers were detected as plan changes.

**Evidence:** the final implementation passes all 73 canonical tests and the test hash was unchanged. The signature and documentation markers pass automatically; the docstring's generic exception description should still be reviewed manually against FR4.1. The code is preserved as delivered rather than reworked for publication.
