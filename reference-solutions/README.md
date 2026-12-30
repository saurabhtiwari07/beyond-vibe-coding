# Reference answers and offline replay

**Spoiler alert:** use after completing the exercises or when the facilitator explicitly announces a replay.

- [vibe-coding/attendance.py](vibe-coding/attendance.py): first-prompt code supplied for this workshop. It is intentionally not corrected.
- [ai-dlc/red/attendance.py](ai-dlc/red/attendance.py): reconstructed RED stub matching the actual demonstrated signature, docstring and NotImplementedError; rebuilt from the final code prefix. Not represented as a recovered byte-exact original file.
- [ai-dlc/green/attendance.py](ai-dlc/green/attendance.py): the actual final AI-DLC implementation supplied and independently verified.
- [ai-dlc/reference-plan.md](ai-dlc/reference-plan.md): student-readable reconstruction of the approved implementation plan from the recorded plan, not a claimed native runtime export.

The original test suite is stored once at [../02-independent-testing/test_attendance.py](../02-independent-testing/test_attendance.py). The Python sources and test suite are preserved byte-for-byte where supplied. The reference code's generic docstring exception clause is a manual-review opportunity; no silent changes were made.

## Reproduce locally without an AI account

From the complete repository folder, activate the prepared venv and run:

```sh
python tools/verify_reference.py
```

For a manual replay, copy the canonical test suite and one reference implementation into a fresh disposable folder. Keep the filename exactly `attendance.py`. Run `python -m pytest test_attendance.py -q --tb=no` there. Switch to another snapshot by creating a separate directory (or replace only the disposable `attendance.py` after recording results). For mutation, follow the optional exercise.

| Reference stage | Reproduced pass | Reproduced fail |
| --- | ---: | ---: |
| First-prompt implementation (packaged file, rerun) | 21 | 52 |
| RED stub | 2 | 71 |
| AI-DLC GREEN | 73 | 0 |
| One deliberate mutant | 66 | 7 |
| Restored GREEN | 73 | 0 |

The slide deck records the original live comparison (20 passed, 53 failed). The supplied first-prompt Python file reproduces 21 passed and 52 failed in the local reference replay; the exact cause of the one-case difference is unconfirmed. Both observations are retained and clearly distinguished. Do not represent the historical slide result as the output of the packaged file. The counts are specific to these files and the same 73-case suite. Different model output, policy or tests can yield different counts. Do not run pytest on the whole repository root because it contains multiple snapshots and the canonical test file is intentionally separated from implementation.

Python/pytest is the only runtime needed to run the replay. No Kiro/API credits are used.
