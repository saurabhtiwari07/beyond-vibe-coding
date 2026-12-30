# Exercise 2 — How do we verify the first solution?

**Time:** 10–15 minutes. Start only after keeping your original AI-generated implementation.

## A. Test your code against the supplied suite

1. Open the repository after the facilitator reveals it. Download or copy [test_attendance.py](test_attendance.py) from this folder. This is the **unchanged** independently generated, human-approved suite of 73 pytest cases.
2. Copy that file into the folder that already contains your original `attendance.py`. Do not change either file yet.
3. Open a terminal in that exact folder. It should contain:

```text
attendance-vibe/
    attendance.py
    test_attendance.py
```

4. Using your prepared Python environment, run:

```sh
python -m pytest test_attendance.py -q --tb=no
```

If you created a local venv but did not activate it, replace `python` with `.\.venv\Scripts\python.exe` on Windows or `./.venv/bin/python` on macOS/Linux. Use `-v` and omit `--tb=no` to inspect individual failures.

5. Record the actual count of passed, failed and collection errors in [../WORKSHEET.md](../WORKSHEET.md). If pytest cannot import the module or collect tests, fix the filename/environment first and do not treat that error as a behavior failure. Do not automatically change the code to make every test pass at this stage.
6. Discuss what was ambiguous in the one-sentence prompt. Did the assistant make a reasonable but different assumption about invalid inputs?

## B. Explore the approved policy

Read [requirements.md](requirements.md). Ask: should 75% qualify? What about 74.95%, zero total, negative values, above-total attendance, strings and Python booleans? Note how requirements specify expected behavior instead of implementation.

A few illustrative acceptance examples:

| Attended | Total | Expected behavior |
| ---: | ---: | --- |
| 75 | 100 | True |
| 1499 | 2000 | False |
| 0 | 10 | False |
| 10 | 10 | True |
| 0 | 0 | Descriptive ValueError |
| 101 | 100 | Descriptive ValueError |

The suite's cases include integer/type validation, threshold precision, extreme boundaries, no silent numeric conversion, public signature, documentation markers and repeated calls. `is True` and `is False` check the exact boolean, rather than merely truthiness.

## C. Learn how the suite was created (optional independent authoring)

Read the [test generation prompt](test-generation-prompt.md). Start a new AI context and provide only approved requirements, not the implementation, the canonical tests or the reference answers. Have it create another suite in a **separate** scratch folder. Review literal expected results, requirement coverage and manual-review items before execution.

If you generate your own tests, their count and outcomes may differ. Use the original supplied 73-case suite for the comparison in this workshop. Do not overwrite it. The test-author role is independent by context and inputs; using the same model in a new context is possible.

## Test quality

See [traceability.md](traceability.md) for the requirement-to-test mapping. A green suite is evidence for the cases tested; it does not establish 100% line coverage or guarantee every requirement (especially qualitative/process requirements). Error-message regexes allow many valid phrasings, but may need human review for semantically equivalent wording. Do not change assertions solely to obtain a passing score.

Next: [AI-DLC hands-on](../03-ai-dlc/README.md).
