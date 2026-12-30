# Alternative — the same engineering process with any LLM

If you cannot install or authenticate AI-DLC, follow these steps with any chat-based LLM or coding assistant. This manual method does not give you the native AWS Labs orchestrator, guard hooks or recorded state automatically. You create equivalent artifacts and enforce the decisions.

Use the clean `attendance-aidlc` folder from the main exercise. Keep test generation in a separate AI conversation. Never give the AI the reference answer.

| Step | What to do | Artifact to save |
| --- | --- | --- |
| 1 | Choose and document practices | `practices.md` |
| 2 | Ask for missing requirements, review decisions and approve | `requirements.md` |
| 3 | Ask a separate test-author context to derive expected outcomes using only approved requirements | `test_attendance.py` and `traceability.md` |
| 4 | Review and approve the canonical assertions, create the provided stub, run pytest | `red-results.txt` and starting hash |
| 5 | Ask for plan, review and approve | `implementation-plan.md` |
| 6 | Implement only attendance.py, rerun canonical suite | `attendance.py`, `green-results.txt` |
| 7 | Compare hash, inspect code and document limitations | `verification-summary.md` |

## Copyable messages

**Requirements context:**

```text
Act as a requirements analyst. The problem is: determine examination eligibility using at least 75% attendance. Ask clarifying questions about threshold, input types/ranges, invalid inputs, output and documentation. Do not write implementation or tests. Stop for human approval of requirements.
```

Answer with the checklist. Ask it to write the precise requirements and stop. Approve them only after comparing to the approved policy.

**Independent test context:** use the separate [test-author prompt](../02-independent-testing/test-generation-prompt.md). Review the new suite separately if you generate one. The official comparison uses the supplied unchanged suite. Execute the provided stub, capture RED, and record hash before the next step.

**Implementation-plan context:**

```text
Act as a software engineer. I have approved requirements and the independently authored pytest suite. RED is established against a minimal stub. Using those requirements and tests, propose the smallest implementation plan and explain how it meets the business rules. Do not write production code yet. Preserve all approved tests and expected outcomes. Stop for approval.
```

Paste the approved requirements, tests (or attach the files) and your RED evidence here. Review the plan.

**After human approval:**

```text
Implement only the approved attendance.py function, following the approved requirements and plan. Do not modify test_attendance.py or add dependencies, UI, storage, network operations or deployment. Return just the code (or edit attendance.py if you have file access). Stop for my review.
```

Run pytest locally with the approved suite and verify its hash. If a requirement legitimately changes, treat it as a new, reviewed baseline rather than editing tests silently. Record the route as manual, not native AI-DLC.

**Offline option:** no AI needed to replay the saved code and tests after attempting the exercises. See the reference guide.
