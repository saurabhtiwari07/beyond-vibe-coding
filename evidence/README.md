# Reference results and test integrity

**Read after completing the exercises.** These results help you check your local reference replay, not predict the outcome of every AI-generated solution.

| Reference stage | Passed | Failed |
| --- | ---: | ---: |
| First-prompt implementation (packaged replay) | 21 | 52 |
| RED stub | 2 | 71 |
| AI-DLC GREEN | 73 | 0 |
| Deliberate comparison mutation | 66 | 7 |
| Restored GREEN | 73 | 0 |

The original rehearsal recorded 20 passed and 53 failed for the first-prompt code. The supplied first-prompt reference instead replays as 21/52. The reason for the one-case difference is unconfirmed; these are separate observations, not interchangeable results. The RED stub is reconstructed from the demonstrated signature and docstring; the supplied reference code and independent suite retain their original bytes. The replay does not reproduce the full native AI-DLC engine history.

Use Python and pytest as described in [SETUP.md](../SETUP.md). To reproduce all five runs locally, execute `python tools/verify_reference.py` from the repository root. This uses disposable copies of the implementations and the same test suite. The mutation is performed on a copy and restored. Verified with Python 3.12.16 and pytest 9.2.0.

## Canonical SHA-256 values

| File | SHA-256 |
| --- | --- |
| [Approved test suite](../02-independent-testing/test_attendance.py) | `cf44834fe96c1e725af525fb5eaec3eb61208e1bddc028e6ae06e1dc6bb21b4e` |
| [First-prompt code](../reference-solutions/vibe-coding/attendance.py) | `ce7166b07fadf688c6e335140b49ea230c925c669b9e32e74f1979b04034fcb3` |
| [AI-DLC GREEN code](../reference-solutions/ai-dlc/green/attendance.py) | `1ca52c38943780f4f6001cea006918f642a334030c992825bd210a28fc030c1b` |
| [Slide PDF](../presentations/Beyond_Vibe_Coding_Workshop.pdf) | `9ce4c4318281f5e7cb8721941f44722a856891f62a7cbc5c20136fc5d9fd7791` |

The Git attributes preserve file bytes across checkouts. Compare your own saved test file's hash before and after implementation; avoid reformatting the approved suite.

## Interpret the results

See [requirement-to-test traceability](../02-independent-testing/traceability.md) for automated checks and manual-review requirements. For example, the reference function's docstring has a generic exception clause which can be improved in a separate documented review.

The first-prompt and structured examples used different requirement detail and feedback. This is an educational comparison, not proof that one model or framework is superior. Green tests do not establish complete correctness or 100% code coverage. The mutation result demonstrates detection of one deliberate defect.
