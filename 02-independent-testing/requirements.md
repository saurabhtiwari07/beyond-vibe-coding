# Requirements: Examination Eligibility Function

## Intent Analysis

The user needs a pure Python function to determine whether a student qualifies for examination based on attendance records. This is a local demonstration implementing a 75% attendance threshold rule. The function validates inputs strictly and raises descriptive errors for invalid data rather than silently accepting malformed values.

**Goals:**
- Provide a clear, testable implementation of the 75% attendance policy
- Demonstrate test-driven development with pytest
- Serve as a learning artifact for the AI-DLC workshop
- Validate inputs explicitly and fail fast on invalid data

**Success criteria:**
- Function correctly implements the >= 75% threshold (inclusive)
- All edge cases and invalid inputs are handled with clear error messages
- Tests achieve 100% coverage of approved requirements
- Code follows PEP 8 and affirmed team practices

## Functional Requirements

### FR1: Core Eligibility Calculation

**FR1.1**: The function signature shall be `eligible(attended: int, total: int) -> bool` and reside in `attendance.py`.

**FR1.2**: The function shall calculate eligibility as `attended / total >= 0.75` (exactly 75% qualifies).

**FR1.3**: The function shall compare the exact attendance ratio to 0.75 without rounding intermediate values. For example, 1499/2000 (74.95%) shall return False.

**FR1.4**: The function shall return True when the attendance ratio is exactly 75% or higher (e.g., 75/100, 3/4).

**FR1.5**: The function shall return False when the attendance ratio is below 75%.

### FR2: Input Validation

**FR2.1**: Both `attended` and `total` must be Python `int` values. The function shall reject `bool` values (which are int subclasses in Python) with a descriptive `ValueError`.

**FR2.2**: The `total` parameter must be strictly greater than zero. The function shall raise `ValueError` if `total` is zero, including the case where both `attended` and `total` are zero.

**FR2.3**: The `attended` parameter must satisfy `0 <= attended <= total`. The function shall raise `ValueError` if:
- `attended` is negative
- `total` is negative
- `attended` exceeds `total`

**FR2.4**: The function shall reject non-integer types (floats, strings, None, etc.) with a descriptive `ValueError`. It shall not silently coerce or convert inputs.

**FR2.5**: Each `ValueError` shall include a descriptive message indicating which constraint was violated.

### FR3: Edge Cases

**FR3.1**: Zero attendance with positive total (e.g., 0/10) is valid input and shall return False.

**FR3.2**: Perfect attendance (e.g., 10/10, attended == total) is valid input and shall return True.

**FR3.3**: Exactly 75% attendance (e.g., 75/100, 3/4) is valid input and shall return True.

### FR4: Documentation

**FR4.1**: The function shall include a docstring with:
- Brief description of purpose
- Parameter descriptions (`attended`: number of classes attended; `total`: total number of classes)
- Return value description (True if eligible, False if not eligible)
- Raises clause documenting `ValueError` conditions
- Note that this implements a fictional workshop policy, not an actual university regulation

## Non-Functional Requirements

### NFR1: Code Quality

**NFR1.1**: The implementation shall follow PEP 8 conventions through manual formatting.

**NFR1.2**: The function shall use type hints as specified: `def eligible(attended: int, total: int) -> bool`.

**NFR1.3**: Type hints do not replace runtime validation; the function shall perform explicit runtime type and value checks.

**NFR1.4**: The implementation shall be minimal, clear, and readable.

### NFR2: Testability

**NFR2.1**: All requirements shall be verifiable through automated tests using pytest.

**NFR2.2**: Tests shall cover all valid input scenarios (eligible, ineligible, boundary cases) and all invalid input scenarios (wrong types, out-of-range values).

**NFR2.3**: Tests shall be written and approved before implementation, following the affirmed ATDD+TDD methodology.

**NFR2.4**: Test assertions shall be approved by the human before execution.

### NFR3: Error Handling

**NFR3.1**: The function shall fail fast on invalid inputs rather than attempting to coerce, normalize, or silently handle malformed data.

**NFR3.2**: Error messages shall be descriptive enough for a caller to understand which constraint was violated.

**NFR3.3**: The function shall raise `ValueError` for all validation failures (not TypeError, AssertionError, or other exception types).

## Constraints

1. **Language**: Python 3.x only
2. **Dependencies**: Only pytest for testing (no production dependencies)
3. **File structure**: Implementation in `attendance.py`, tests in `test_attendance.py`, both co-located in project root
4. **No deployment**: Local demonstration only; no deployment infrastructure
5. **No UI**: Function-only interface; no command-line interface, GUI, or web interface
6. **No persistence**: No database, file I/O, or state management
7. **No remote operations**: No network calls, remote Git, or external services
8. **No automated tooling**: No formatters (Black), linters (Ruff/Flake8), or type checkers (mypy) beyond pytest

## Assumptions

1. **Python version**: Python 3.7 or later is available (for type hints support)
2. **pytest availability**: pytest is installed and available for running tests
3. **Integer arithmetic**: Standard Python integer arithmetic is sufficient; no special handling for arbitrarily large integers is required
4. **Boolean subclass handling**: The implementation will explicitly reject `bool` values despite their int subclass relationship
5. **Workshop context**: This is a learning artifact, not production code; the 75% threshold is fictional

## Out of Scope

1. Reading attendance data from files, databases, or external systems
2. Calculating attended/total from raw attendance records
3. Command-line interface for invoking the function
4. Configuration files or external settings
5. Logging or monitoring
6. Multiple eligibility thresholds or configurable thresholds
7. Partial credit or weighted attendance
8. Date/time handling or class scheduling
9. Student identification or authentication
10. Reporting or analytics beyond the boolean eligibility decision
11. Performance optimization (the simple calculation is sufficient)
12. Internationalization or localization

## Open Questions

None. All requirements have been clarified through the requirements analysis interview.

## Traceability

Requirements are derived from:
- **[desc]** Initial description: "Build a local Python function eligible(attended, total) to determine examination eligibility. Students must have at least 75% attendance."
- **[Q1-Q12]** Requirements analysis interview answers
- **[scope]** Workflow-selected scope: express (minimal process)
- **[practices]** Affirmed team practices: custom ATDD+TDD, pytest, manual PEP 8, local-only

All functional requirements (FR1-FR4) and non-functional requirements (NFR1-NFR3) are testable and will be traced to test cases in the test generation stage.
