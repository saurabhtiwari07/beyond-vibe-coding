# Implementation plan — human review checklist

Review your agent's proposed plan only after meaningful RED. It should cover:

- [ ] Keep the public module and typed function signature.
- [ ] Explicitly validate input types and reject bool/non-int without coercion.
- [ ] Reject invalid values with descriptive ValueError messages.
- [ ] Apply the exact inclusive 75% rule without rounding.
- [ ] Return exact bool for valid inputs.
- [ ] Document the fictional policy and the complete public contract.
- [ ] Make minimal readable implementation changes in attendance.py.
- [ ] Preserve the approved suite byte-for-byte, including expected outcomes.
- [ ] Use the existing pytest environment and rerun the approved suite after implementation and changes.
- [ ] No new tooling, UI, database, deployment or remote Git.

Discuss floating-point precision. Because valid total is positive, an exact integer comparison can represent the threshold without intermediate rounding; let students or their coding agent derive the expression.

Document the plan and review it. Approve it **before** business logic is written. See the reference-plan summary after the exercise for the verified implementation strategy, not before.
