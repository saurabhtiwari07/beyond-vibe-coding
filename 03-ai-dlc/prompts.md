# AI-DLC guided prompts and checkpoints

**Do not paste every prompt at once.** Use the next prompt only after the preceding stage is complete and reviewed. These are the workshop choices and adapted replay prompts derived from the actual run. Generated questions, file paths, menus and stage names can vary by installed release.

## 1. Start a new intent in a fresh project

In the configured Kiro **aidlc** agent chat, the original workshop used:

```text
/aidlc --scope express --add practices-discovery --guard-policy strict --plan-approval on --test-strategy standard "Build a local Python function eligible(attended, total) to determine examination eligibility. Students must have at least 75% attendance. Use Python and pytest with a test-first approach. Clarify requirements and stop for approval before generating tests or implementation. No UI, database, deployment or remote Git."
```

If the syntax is not accepted, use the release's documented invocation (e.g. /aidlc followed by the description; Codex CLI uses the documented skill invocation) and select the same configuration interactively. Do not guess flags or disable guards. See the [CLI guide](https://awslabs.github.io/aidlc-workflows/guide/12-cli-commands/).

Expected configuration: Express scope, Practices Discovery included, Standard test strategy, strict guards and plan approval. If operation stages appear, ask the agent to propose removing deployment pipeline, deployment execution and observability stages (local-only function). Review and approve the revised plan. Actual rehearsed stages: Practices Discovery → Requirements Analysis → Code Generation → Build and Test.

## 2. Practices Discovery

Use the [practices checklist](practices-discovery.md) to answer the interview. When the agent offers editing the questions file directly, prefer that to repeated turns (use the correct file generated in your environment). In particular, specify:

```text
Use a custom ATDD plus TDD methodology with Assertion First. Agree and approve business requirements first. Derive executable acceptance tests independently from those requirements in a separate AI test-author context. Approve expected outcomes before running tests. Establish RED before implementation. Present the implementation plan for human approval after RED. Implement minimally, preserve approved assertions, reach GREEN, and rerun regression tests. Use only Python and pytest. Keep work local. Do not install additional tools, commit, push or deploy.
```

When answers are complete:

```text
I have completed the practices interview file. Review my answers briefly and present the agreed practices for approval. Stop at the approval gate.
```

Review the discovered rules. Approve only when they match the checklist.

## 3. Requirements Analysis

```text
Ask concise clarification questions about the function signature, inclusive threshold, no rounding, valid integer inputs, invalid types and values, edge cases, boolean return type, exceptions and function documentation. Do not write tests or production code. Stop for requirements approval.
```

Answer using [requirements-analysis.md](requirements-analysis.md). Read the generated requirements document. Compare with the workshop's approved requirements in `../02-independent-testing/requirements.md` to ensure comparable behavior. Do not approve until all rules match (or explicitly label your experiment as a different policy). Ask for clarification rather than accepting hidden assumptions.

Human Gate 1: approve requirements. Save the approved document. If the next stage threatens to implement immediately, explicitly stop and say the approved tests must first be supplied and run against a stub.

## 4. Independent acceptance tests (separate context)

If authoring from scratch, use `../02-independent-testing/test-generation-prompt.md` and only the approved requirements in another chat. Review and approve all expected outcomes manually. For the in-class comparison, copy the provided canonical 73-case `test_attendance.py` unchanged.

Create the minimal typed stub from [README.md](README.md) (or use the [reconstructed RED stub](../reference-solutions/ai-dlc/red/attendance.py) in this repository). This is not implementation. Ensure pytest can import the stub. Record the file hash before testing.

Human Gate 2: approve assertions, then execute `python -m pytest test_attendance.py -q --tb=no`. Confirm meaningful RED failures, not collection errors.

## 5. Code Generation (after RED)

Tell your agent the existing files are newly created as part of this project (not a legacy project needing reverse engineering). The workshop used newly created test and stub files; when asked whether it is existing code, choose the new project option if true.

```text
The requirements are approved. The independently authored test_attendance.py already exists; I have reviewed and approved its assertions. The stub attendance.py is newly created. I have recorded RED against these tests. Preserve the approved test file exactly. Review the requirements and RED evidence, produce a minimal code-generation plan, and stop for my approval before replacing the stub. Use the existing local pytest environment; no new dependencies, commits or deployment.
```

Record the actual RED counts in your prompt if helpful. Review the plan against [implementation-plan-checklist.md](implementation-plan-checklist.md), not the reference answer.

Human Gate 3: approve the plan only if it preserves the test contract and covers requirements. Then:

```text
Approve the reviewed implementation plan. Implement only attendance.py, preserving the approved test file and requirements. Run the existing pytest suite. Report the results and stop for review. Do not add dependencies, commit or deploy.
```

Review the code and outputs. If tests fail, inspect the failure against the approved requirements. Revise only the implementation unless a legitimate requirement/test change is explicitly approved and tracked. Record hash equality.

## 6. Build and Test / closure

```text
Verify the completed implementation against the approved requirements and unchanged test suite. Document the actual pytest results, test integrity, traceability and any manual-review limitations. Stop for final approval. No reimplementation, new dependencies, commits, remote operations or deployment.
```

If you have independently verified the results, allow reuse of that evidence instead of repeatedly spending credits. Complete the workflow approval after reviewing Build and Test outputs.

If the UI repeats a plan-approval gate after marking completion boxes, inspect the diff. Approve again only if the changes are completion markers and the intended approved plan is still intact; otherwise request correction. If a network error interrupts a prompt, inspect the state and resume the last appropriate gate, rather than resending every earlier prompt.
