# Evidence and reproducibility

## Provenance

The first-prompt implementation and final AI-DLC implementation are the exact uploaded code files from the workshop. The canonical test file is the exact uploaded approved file used in the final mutation experiment (CRLF line endings retained; its normalized text matches the earlier approved suite). The student PDF is an export of the revised private presenter deck, including the single-repository reveal on slide 3; its page 11 includes the optional measured mutation result (hidden in the presenter deck). The private editable deck and its speaker notes are not distributed.

The RED stub is a reconstruction based on the demonstrated stub and preserved final signature/docstring; the original 71-fail / 2-pass RED output was recorded in the workshop. The original complete AI-DLC native project state was not provided, so the repository documents and replays the exercise without claiming to reconstruct engine history.

## Observed reference outcomes

The original classroom rehearsal screenshot recorded 20 passed/53 failed for the first-prompt implementation, 2 passed/71 failed for RED, and 73 passed/0 failed for the final AI-DLC code. Slide 10 records those historical counts and separately labels the packaged first-prompt replay (21/73). In the new local repository verification, the supplied first-prompt file instead reproduces **21 passed/52 failed** against the exact canonical suite. The exact cause of the one-case difference is unconfirmed. We preserved the supplied code and tests and report the two observations separately. The reconstructed RED stub, GREEN and mutation counts reproduce the deck results.

The follow-up experiment on 25 December 2026 reproduced 73/0, 66/7 after the single threshold mutation, then 73/0 after restoration. It was run using Python 3.12.16 and pytest 9.2.0.

- [Mutation run data](mutation-run-2026-12-25.json)
- [Original baseline log](baseline.log)
- [Mutated log](mutated.log)
- [Restored log](restored.log)
- [Repository verification report](repository-verification.json) — separately rerun during packaging.

The log times are observations from their respective runs, not performance claims.

Canonical SHA-256 values (exact bytes):
| File | SHA-256 |
| --- | --- |
| [Canonical test suite](../02-independent-testing/test_attendance.py) | `cf44834fe96c1e725af525fb5eaec3eb61208e1bddc028e6ae06e1dc6bb21b4e` |
| [First-prompt code](../reference-solutions/vibe-coding/attendance.py) | `ce7166b07fadf688c6e335140b49ea230c925c669b9e32e74f1979b04034fcb3` |
| [Final AI-DLC code](../reference-solutions/ai-dlc/green/attendance.py) | `1ca52c38943780f4f6001cea006918f642a334030c992825bd210a28fc030c1b` |
| [Student slide PDF](../presentations/Beyond_Vibe_Coding_Workshop.pdf) | `9ce4c4318281f5e7cb8721941f44722a856891f62a7cbc5c20136fc5d9fd7791` |

The `.gitattributes` file preserves the exact code and test bytes across Git checkouts. A student's saved test copy must be independently compared before/after. Avoid auto-formatting the canonical test file.

## Scope of the evidence

The comparison is within this one workshop exercise. A model receiving a complete direct specification and independent feedback could also pass all 73; the difference does not isolate the causal effect of the framework. Passing tests alone does not establish complete requirement fulfillment, line coverage, general correctness or test adequacy. The original AI-DLC implementation passes the automated docstring markers but its exception description is generic and can be expanded during a documented manual-review follow-up.
