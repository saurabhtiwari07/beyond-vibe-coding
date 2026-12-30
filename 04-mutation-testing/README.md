# Optional Exercise 4 — Can our tests catch a deliberate defect?

**Time:** 5–10 minutes. Begin with a green implementation and the approved test file. This is optional so the main workshop can finish on time.

Mutation testing assesses a test suite by making a small intentional change to production code (a mutant), then rerunning the same tests. We introduce a **Relational Operator Replacement (ROR)** boundary mutation. We do not change the requirements or test assertions.

## Steps

1. Create a disposable project folder called `attendance-mutation`. Copy the verified AI-DLC implementation and the unchanged test file into it. Never edit the original AI-DLC solution or your approved test file.
2. Run `python -m pytest test_attendance.py -q` in that folder. Confirm all 73 pass (for the reference implementation).
3. Find the exact threshold comparison. In the reference implementation, the line is:

```python
return 4 * attended >= 3 * total
```

Change **only** `>=` to `>`:

```python
return 4 * attended > 3 * total
```

If your independently generated solution uses a different expression, this specific one-line experiment may not apply verbatim. Use the reference solution for comparable counts.

4. Predict: what happens at exactly 75%? What should the requirements say? Run the unchanged suite:

```sh
python -m pytest test_attendance.py -q --tb=no
```

5. Record the actual results. If previously passing tests fail because of the introduced defect, the mutant is **killed**. If all pass, it **survived**, suggesting a possible testing gap (or a mutation not changing behavior).
6. Restore the original comparison and rerun. Verify all 73 pass, and the implementation and test hashes match their pre-mutation values.

## Verified experiment

| Stage | Passed | Failed |
| --- | ---: | ---: |
| Original AI-DLC code | 73 | 0 |
| Mutated comparison | 66 | 7 |
| Restored original | 73 | 0 |

At exactly 75%, the mutated code incorrectly returns False. Seven test cases detect the introduced defect. See [experiment-results.md](experiment-results.md) and the [evidence](../evidence/README.md). This proves detection of this one specific fault, not a complete mutation-analysis score. Installation of a mutation-testing tool or another AI generation is unnecessary.

For a quick automated reproduction (from repository root): `python tools/verify_reference.py`. It runs the mutation on a temporary copy and restores it, leaving the source files untouched.
