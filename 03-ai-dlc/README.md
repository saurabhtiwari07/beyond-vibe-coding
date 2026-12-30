# Exercise 3 — Build with AI-DLC and a test-first engineering process

**Time:** 25–45 minutes for guided hands-on; an authenticated framework run can take longer. Work in pairs if account access is limited.

You will build in a **new** `attendance-aidlc` directory, separate from your first solution. Do not copy the vibe-coded implementation into this project. This exercise demonstrates the process, not a particular commercial tool.

## Choose a route

- **Route A — AI-DLC using Kiro:** follow [installation-guide.md](installation-guide.md) then [prompts.md](prompts.md). Complete the human approvals below. The exact flow in your version may look different.
- **Route B — Any LLM:** follow [manual-workflow.md](manual-workflow.md) for the same process without installing AI-DLC. Keep your own files as artifacts and enforce the approvals yourself.
- **Route C — Offline reference replay:** after the exercise/reveal, follow [../reference-solutions/README.md](../reference-solutions/README.md). Label it a replay rather than a fresh AI-DLC run.

## Workflow at a glance

| Stage | Output | Human decision |
| --- | --- | --- |
| Practices Discovery | Agreed development and testing method | Confirm local scope and test-first policy |
| Requirements Analysis | Precise approved business requirements | Gate 1: approve requirements |
| Independent test authoring | Executable pytest cases and traceability | Gate 2: review and approve expected outcomes |
| RED | Test results before business logic | Confirm failures are real behavior gaps |
| Code Generation | Proposed implementation plan | Gate 3: approve plan after RED |
| Construction | Minimal implementation and unchanged tests | Review code and GREEN results |
| Build and Test | Verification results and manual-review record | Approve closure |

AI-DLC may include other stages on a larger project. Express, Practices Discovery, Standard test strategy, strict guard and plan approval were our chosen configuration.

## Step 1 — Decide practices and approve requirements

Read [practices-discovery.md](practices-discovery.md) and [requirements-analysis.md](requirements-analysis.md). Complete the interviews (or discuss manually). Keep the full agreed requirements as `requirements.md` in your clean project. The comparison uses the approved policy in [../02-independent-testing/requirements.md](../02-independent-testing/requirements.md). Confirm the rules before any business code is written.

## Step 2 — Approve independent tests

Use the test-author prompt in [../02-independent-testing/test-generation-prompt.md](../02-independent-testing/test-generation-prompt.md) for a separate test-author context, or use the provided 73-case suite. In the comparison, use the provided suite unchanged. The test file and stub go in the new project folder, alongside the approved requirements as appropriate.

For this workshop, the approved suite has 73 cases; this is not a required number in AI-DLC. Review sample expected outcomes and [traceability](../02-independent-testing/traceability.md) before executing.

## Step 3 — Establish RED

Create `attendance.py` containing just the signature and docstring plus a placeholder error. This stub contains no eligibility business logic.

```python
def eligible(attended: int, total: int) -> bool:
    """Determine eligibility under a fictional workshop policy.

    Args:
        attended: Number of classes attended.
        total: Total number of classes.

    Returns:
        True if eligible, False otherwise.

    Raises:
        ValueError: If class counts are invalid.
    """
    raise NotImplementedError("Business rules not implemented")
```

Copy the unchanged `test_attendance.py` beside it. Alternatively, copy the [reconstructed RED stub](../reference-solutions/ai-dlc/red/attendance.py) into your own new project as `attendance.py`. Do not open the GREEN solution yet.

Open a terminal in the working project (you can use a venv created there):

```sh
python -m pytest test_attendance.py -q --tb=no
```

Expected with this stub and the approved suite: **71 failed, 2 passed**. The signature and documentation marker tests already pass. Other failures are expected because the function has no implemented business rules. A wrong working directory, missing dependency, import error or syntax error is **not** meaningful RED.

Record the counts. Save the test hash:

Windows PowerShell:

```powershell
(Get-FileHash .\test_attendance.py -Algorithm SHA256).Hash
```

macOS/Linux:

```bash
# macOS (also works on many Linux distributions)
shasum -a 256 test_attendance.py
# or Linux
sha256sum test_attendance.py
```

Cross-platform, using the same interpreter:

```sh
python -c "import hashlib; print(hashlib.sha256(open('test_attendance.py','rb').read()).hexdigest())"
```

Keep the hash from your own exact test file; the repository's canonical hash is recorded in [../evidence/README.md](../evidence/README.md). Some downloads or editors convert newlines, so the best check is equality before and after your own run.

## Step 4 — Approve a plan and implement

Let the AI coding assistant propose a minimal implementation plan, using approved requirements and tests. Check it against [implementation-plan-checklist.md](implementation-plan-checklist.md). Approve only after RED.

Ask it to implement `attendance.py` without editing the tests. If using browser chat, copy just the production code into that file. Review the implementation and run:

```sh
python -m pytest test_attendance.py -q
```

Target: **73 passed** with the canonical suite. A student's run may still have failures. Investigate each against the requirements; correct the implementation, not the expectations. Re-run the hash command and verify it matches your saved test hash. If you genuinely find a test/requirement defect, stop, document and approve a new baseline separately. Do not use it in the unchanged-suite comparison.

## Step 5 — Close and reflect

Record code review observations, actual RED/GREEN counts, integrity check and any manual review gaps. Record AI-DLC artifact names or equivalent manual files. Approve Build and Test and close the workflow after verification. Deployment is outside scope.

Compare with your first solution in the worksheet. Differences reflect the richer specification, guidance and test feedback, as well as possible model behavior. This is an educational comparison, not a controlled model benchmark.

Optional next: [Mutation testing](../04-mutation-testing/README.md).
