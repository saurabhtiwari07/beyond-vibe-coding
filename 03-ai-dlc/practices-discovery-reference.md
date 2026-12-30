# Practices Discovery Interview

This interview settles how the team works for this project. The defaults come from the framework's standard practices and the three specialist reviews.

---

## Q1: Way of Working

**Integration branch**: The lead draft proposes `main` as the branch where work is integrated.

A. Keep `main` as the integration branch
B. Use a different branch (please specify)
X. Other (please specify)

[Answer]: B. Use the existing local `master` branch. Keep this demonstration local; do not create commits, push changes, or configure remote Git.

---

## Q2: Walking Skeleton

Build a thin end-to-end slice first? A walking skeleton is a minimal version that runs the whole way through, built first to prove the pieces connect before the real features go in.

For this single-function demonstration, a walking skeleton is not applicable—the entire implementation is already minimal.

A. Agree - no walking skeleton needed for this project
B. Build a skeleton first anyway
X. Other (please specify)

[Answer]: A. No walking skeleton needed for this project.

---

## Q3: Testing Posture

The lead draft proposes **test-driven development (TDD)** with **test-first ordering**: write each test before implementing its corresponding functionality.

**Testing methodology**:
A. Test-driven development (TDD) - write tests first, as proposed
B. Behavior-driven development (BDD) - feature scenarios drive tests
C. Test-after - implement first, then add tests
X. Other methodology (please specify)

[Answer]: X. Custom methodology: ATDD + TDD. Define and approve business requirements first. Derive executable acceptance tests independently from approved requirements using a separate AI test-author context. Apply Assertion First and require human approval of expected outcomes. Execute approved tests before implementation and record RED. Approve the implementation plan only after RED. Implement minimal production code using TDD, preserve approved test assertions, achieve GREEN, refactor if needed, and rerun regression tests. Use Python and pytest only. Stop for human approval before implementation.

**Test organization**:
A. Co-locate test file beside implementation (`eligible.py` and `test_eligible.py` in root)
B. Separate tests/ directory structure
X. Other (please specify)

[Answer]: A. Co-locate the implementation and tests in the project root, using the agreed filenames `attendance.py` and `test_attendance.py`.

**Coverage target**:
A. 100% line coverage as a hard gate (tests must cover every line)
B. 100% as an aspirational target (aim for it, but don't block on minor gaps)
C. Different target (please specify)
X. Other (please specify)

[Answer]: C. Cover all approved requirements, including boundary cases and invalid inputs. Do not require a numerical code-coverage threshold or install additional coverage tools for this demonstration.

**Type checking**:
A. Type hints required (already mandated), plus mypy static checking in strict mode
B. Type hints required, mypy optional or skipped for this demonstration
X. Other (please specify)

[Answer]: B. Type hints required; skip mypy for this demonstration.

---

## Q4: Linting and Formatting

The lead draft proposes **Black** for formatting and **Ruff** (or Flake8) for linting.

**Formatter**:
A. Black with default settings
B. Different formatter (please specify)
X. Other (please specify)

[Answer]: X. Follow PEP 8 through manual formatting. Do not install or run an additional formatter.

**Linter**:
A. Ruff (modern, fast, comprehensive)
B. Flake8 (traditional)
C. No linter (manual review only)
X. Other (please specify)

[Answer]: C. No linter; manual review only.

**Linter enforcement**:
A. Linting errors block the build (strict enforcement)
B. Linting errors are advisory (warnings, not blockers)
X. Other (please specify)

[Answer]: X. Not applicable because no linter is required.

---

## Q5: Error Handling

For invalid inputs to `eligible(attended, total)`:

A. Explicit validation with descriptive `ValueError` exceptions (recommended)
B. Assume well-formed inputs, no runtime validation
X. Other (please specify)

[Answer]: A. Explicit validation with descriptive `ValueError` exceptions. Establish the precise invalid-input rules during Requirements Analysis.

---

## Q6: Documentation

A. Comprehensive function docstring only (minimal, appropriate for express scope)
B. Add README.md explaining project purpose and usage
C. Both function docstring and README
X. Other (please specify)

[Answer]: A. Function docstring only, alongside the native AI-DLC workflow artifacts. No additional README is required.

---

## Q7: Deployment

This is a local demonstration with no deployment infrastructure.

A. Agree - no deployment practices needed
X. Other (please specify)

[Answer]: A. No deployment practices or infrastructure needed.

---

## Q8: Code Style

The lead draft proposes Python idiomatic conventions: `snake_case` naming, PEP 8 compliance, explicit over implicit.

A. Agree with Python standard conventions
B. Specify additional conventions (please specify)
X. Other (please specify)

[Answer]: A. Follow standard Python conventions and keep the implementation minimal, clear, and readable.

---
