# Beyond Vibe Coding
### From AI-generated code to AI-driven software engineering

A hands-on Python workshop. We start with a simple attendance eligibility prompt, then apply a structured engineering process to the same problem. The examination policy is fictional.

**One repository for all exercises:** <https://github.com/saurabhtiwari07/beyond-vibe-coding>

> **Live workshop participants:** if you have not yet saved your first AI-generated solution, stop here. Follow only the prompt shown by your facilitator. Do not open the tests, requirements, slides or reference answers until you have saved the original code. After the facilitator reveals this repository, come back here and start with Exercise 02.

## Start here

**Before the reveal:** have Python 3.12, an editor and an AI assistant ready. The facilitator will display the first prompt. Save your initial response as `attendance.py` in its own empty `attendance-vibe` folder without making fixes.

**At the reveal:** download this repository once (GitHub **Code > Download ZIP**) or clone it:

```sh
git clone https://github.com/saurabhtiwari07/beyond-vibe-coding.git
cd beyond-vibe-coding
```

If using ZIP, extract it and open the folder containing this README. Follow [SETUP.md](SETUP.md) to prepare Python and pytest. You do not need GitHub credentials or an AWS cloud account. Keep this repository as your read-only guide and source of supplied files. Open only your own separate working folders in your AI coding assistant.

## Hands-on exercises

| Order | What you will do | Instructions |
| --- | --- | --- |
| 01 | Generate and save your first solution using any AI assistant | [First prompt](01-vibe-coding/README.md) (already completed if you are at the reveal) |
| 02 | Copy the unchanged 73-case test file beside your first solution, run pytest and record the results | [Independent testing](02-independent-testing/README.md) |
| 03 | Agree on practices and requirements, approve assertions, establish RED, approve a plan and implement until GREEN in a new folder | [AI-DLC hands-on](03-ai-dlc/README.md) |
| 04 | Change one comparison operator in a copy of the GREEN implementation, run the same tests and restore it | [Optional mutation testing](04-mutation-testing/README.md) |

### Quick start at Exercise 02

1. Copy [02-independent-testing/test_attendance.py](02-independent-testing/test_attendance.py) to your `attendance-vibe` folder (beside `attendance.py`).
2. Open your terminal inside `attendance-vibe` using the Python environment prepared in [SETUP.md](SETUP.md).
3. Run the following command:

```sh
python -m pytest test_attendance.py -q
```

4. Record your actual pass/fail counts in [WORKSHEET.md](WORKSHEET.md). Keep the original code and frozen tests unchanged. A collection/import error is a setup issue; see [TROUBLESHOOTING.md](TROUBLESHOOTING.md).
5. Continue to Exercise 03 when the facilitator asks. Use the provided test suite in a fresh `attendance-aidlc` folder. Read the AI-DLC guide for the native Kiro route or the equivalent workflow with any LLM. If live AI access is unavailable, use the labelled reference replay.

## After hands-on: revise and replay

- [Student slide PDF](presentations/Beyond_Vibe_Coding_Workshop.pdf) — full slide-only presentation with optional mutation appendix. It includes results and should be read after attempting the exercises. The editable deck and speaker notes are private.
- [Reference solutions](reference-solutions/README.md) — completed first-prompt and AI-DLC implementations, reconstructed RED stub and approved plan. Use these only after attempting the exercises or for a clearly labelled offline replay.
- [Evidence and test integrity](evidence/README.md) — test outcomes, traceability and SHA-256 values.
- [Further reading](REFERENCES.md) — official documentation and research reference.
- [Facilitator guide](facilitator/README.md) — delivery sequence and backup options.

To replay all five scenarios without AI, run from the repository root with your prepared Python environment:

```sh
python tools/verify_reference.py
```

This runs isolated copies of the reference implementations against the same approved suite and checks the hashes. The historical rehearsal first-prompt result was 20/73; the packaged first-prompt reference replays as 21/73. The cause of the one-case difference is unconfirmed. Both observations are preserved.

## What you will learn

- Clarify business requirements before coding.
- Use ATDD, TDD and Assertion First to review expected behavior independently of implementation.
- Establish meaningful RED and verify GREEN against unchanged assertions.
- Use mutation testing to check whether tests detect a deliberately introduced defect.
- Understand how human approvals, saved artifacts and guardrails support repeatable engineering.

AI-DLC (AI-Driven Development Life Cycle) provides a structured workflow for these practices. The AWS Labs implementation used with Kiro is one option; the engineering approach also works manually with other assistants. The chosen custom test-first workflow is our teaching configuration, not a requirement of every AI-DLC project.

Passing 73 cases demonstrates that those cases passed. It does not prove complete correctness, 100% code coverage or superiority of a model. The first-prompt and structured runs have different requirement detail and feedback, so the comparison is educational rather than a controlled tool benchmark.

See [publication checklist](facilitator/PUBLISHING.md) before making subsequent updates.
