# Beyond Vibe Coding
### From AI-generated code to AI-driven software engineering

A practical Python workshop that starts with a tiny examination-eligibility function and develops it using a disciplined engineering process. The examination policy is fictional and is not a real university rule.

**Audience:** students who know basic Python functions, conditions, exceptions and how to open a terminal. No cloud service, AWS account, deployment, database or GitHub account is required for the lab itself. You need an AI assistant for live generation; the reference replay also works without one.

> **Live workshop participants:** do not clone or open this complete answer kit until your facilitator releases it. Use the staged handouts first. This repository includes approved requirements, expected results, test code and reference answers.

## Learning outcomes

- Experience what a simple prompt does well and where ambiguity produces different behavior.
- Separate business requirements from implementation.
- Use AI-DLC (AI-Driven Development Life Cycle) or equivalent human-controlled engineering steps.
- Combine acceptance test-driven development (ATDD), test-driven development (TDD) and Assertion First.
- Use independently derived expected results and keep approved assertions unchanged.
- Observe RED (behavior not implemented), GREEN (tests pass), and a deliberate code mutation.
- Distinguish passing a test suite from proving complete correctness.

## Where to start

1. Read [SETUP.md](SETUP.md) and prepare your environment.
2. [Exercise 1: first solution](01-vibe-coding/README.md) — only the initial prompt.
3. [Exercise 2: independent verification](02-independent-testing/README.md) — run and understand the approved test suite.
4. [Exercise 3: AI-DLC](03-ai-dlc/README.md) — clarify, approve, independently test, implement and verify. Choose the Kiro path or any-LLM path.
5. [Exercise 4: mutation testing](04-mutation-testing/README.md) — optional backup and extension.
6. [Reference solutions](reference-solutions/README.md) — use only after attempting the exercises, or for an explicitly labelled replay.

Use [WORKSHEET.md](WORKSHEET.md) to record results and reflections. See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common errors. The [student slide PDF](presentations/Beyond_Vibe_Coding_Workshop.pdf) follows the same sequence and includes optional mutation testing on page 11. Share the PDF only after the first-prompt experiment and hands-on exercises, as it contains results and answers. The editable presentation and speaker notes are private and not included.

## Repository map

| Folder | What it contains |
| --- | --- |
| `01-vibe-coding/` | Original classroom prompt and instructions |
| `02-independent-testing/` | Frozen 73-case pytest suite, approved requirements, independent test-author prompt, traceability |
| `03-ai-dlc/` | AI-DLC setup, prompts, decisions and approval checkpoints, alternative workflow |
| `04-mutation-testing/` | Optional deliberate-defect exercise |
| `reference-solutions/` | Authentic first-prompt and final AI-DLC implementations, reconstructed RED stub |
| `evidence/` | Recorded execution results and integrity information |
| `facilitator/` | Reveal sequence, timing, offline fallback and publishing instructions |
| `tools/` | Safe, repeatable local reference verification and handout builder |
| `presentations/` | Student slide PDF only (no editable deck or speaker notes) |

## Quick reference verification (after the reveal)

From this repository root, using the Python environment prepared in SETUP.md:

```sh
python tools/verify_reference.py
```

This runs each snapshot in its own temporary directory, uses the same approved test file, introduces and restores one mutation in a copy, and checks the expected counts and hashes. It does not use an AI service or modify the reference files. See [evidence/README.md](evidence/README.md). Note that the reproduced first-prompt file passes 21/73, whereas the historical slide records 20/73. We retain both observations; the cause of the one-case difference is unconfirmed.

## What AI-DLC adds

An AI model can produce excellent code with a well-specified prompt. The point of this workshop is not to prove one tool is superior. AI-DLC supplies a structured workflow with artifacts, approvals and guardrails; the engineering practices can also be performed manually with another assistant. The workshop uses the AWS Labs implementation in Kiro as one example. The custom test-first/independent-test method is **our chosen workflow**, not a universal requirement of AI-DLC.

The code and tests are small on purpose. All activities are local, and the same approved suite is used for both implementations. Passing 73 cases is evidence for those cases; it is not a proof of all possible behavior, numerical code coverage, or superiority of a model.

See [REFERENCES.md](REFERENCES.md) for official documentation and further reading. This local package is prepared for the workshop; see [publishing checklist](facilitator/PUBLISHING.md) before making it public.
