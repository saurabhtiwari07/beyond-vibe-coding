# Independent test author prompt

Use a fresh chat with **only** the approved requirements document. Keep implementation code, original sample solutions, the canonical test suite and previous code-generation conversations outside that context.

Copy the following prompt, then paste the complete contents of `requirements.md` beneath it.

```text
Act as an independent software test engineer using ATDD, TDD and Assertion First. Based exclusively on the approved requirements document provided below, generate test_attendance.py using pytest. Derive expected outcomes independently from the requirements. Use literal expected results rather than calculating them with the implementation formula. Cover all functional behavior, boundary conditions, invalid types and invalid values. Trace each test to the exact requirement IDs. Verify descriptive ValueError messages without imposing arbitrary exact message wording. Identify any qualitative or process requirements requiring manual review. Do not generate, inspect or suggest production implementation code. Stop after delivering the test file and a concise requirement-to-test mapping.

Approved requirements:
```

## Review before execution

- The function contract and expectation list match the approved requirements.
- Inputs and expected results are literal, not calculated using the implementation's logic.
- Requirements IDs map to observable cases; review the limits.
- Invalid cases check the required exception and useful message. Multiple violations do not imply a mandated validation order.
- Check for mock/skip/xfail or self-fulfilling assertions that hide errors.
- Separate automated checks from manual review; approve the expected outcomes first.
- Save an approved copy and compute its SHA-256. Preserve that copy unchanged.

The workshop-provided suite is already approved. For a new suite, do the review rather than assuming AI output is automatically trusted.
