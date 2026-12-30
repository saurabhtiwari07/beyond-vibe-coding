# Mutation-testing experiment results (25 December 2026)

Tested the AI-DLC reference function with the exact approved test file. The experiment copied both into an isolated directory. Python 3.12.16, pytest 9.2.0.

| Stage | Observed result | Exit status |
| --- | --- | ---: |
| Original | 73 passed | 0 |
| Code mutant (>= becomes >) | 66 passed, 7 failed | 1 |
| Restored | 73 passed | 0 |

All seven failures are associated with the incorrect rejection of an exactly-75%-attendance case:

- Exact threshold (75/100).
- Exact fraction (3/4).
- Scaled fraction (6/8).
- Exact 75% (1500/2000).
- Exact large ratio (750000/1000000).
- Keyword-argument contract test.
- Independent-calls behavior test.

The exact original implementation bytes were restored, and the test-file SHA-256 was unchanged across all runs. See [reference results and test integrity](../evidence/README.md). The supplied verifier reruns the same experiment locally.

**Interpretation:** Code change, not requirement change. The mutant was killed by the unchanged independent suite. A single detected mutant cannot support a claim of complete fault detection or an overall mutation score.
