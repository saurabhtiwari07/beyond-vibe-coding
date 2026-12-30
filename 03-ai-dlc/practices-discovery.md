# Practices Discovery — our workshop decisions

Before coding, agree how you will work. These choices suit a two-argument Python function, not every software project.

| Topic | Agreed workshop decision | Why |
| --- | --- | --- |
| Way of working | Local branch; no commits, pushes or remote Git in the lab | No shared infrastructure needed |
| Walking skeleton | Not applicable | Single pure function |
| Test methodology | Custom ATDD + TDD, Assertion First | Approve business behavior, tests and expected outcomes **before** implementation |
| Independent test author | Fresh context with requirements only | Avoid merely testing what the implementation already does |
| Order | Requirements approval → test authoring → assertion approval → RED → plan approval → implementation → GREEN → review / regression | Observable evidence and human control |
| Test framework | pytest; `attendance.py` and `test_attendance.py` side by side | Simple local run |
| Coverage goal | Cover approved requirements and important boundary/invalid cases; no numerical coverage gate | Requirements coverage differs from measured line coverage |
| Type hints | Required; no mypy | Clarity without extra tooling |
| Formatting and linting | Manual PEP 8 review; no Black/Ruff/Flake8 | Keep dependency and scope small |
| Invalid inputs | Descriptive `ValueError` | Do not hide errors by coercing data |
| Documentation | Function docstring + workflow artifacts | Appropriate for the function |
| Deployment | None | Local demonstration only |
| Code style | Minimal, readable Python | Avoid unnecessary architecture |

See [practices-discovery-reference.md](practices-discovery-reference.md) for the actual completed practice interview. Its local branch name reflects the original machine; use your existing local branch rather than creating another or changing branch names unnecessarily. The student handout uses this summarized checklist.

### What each term means

- **ATDD:** agree what business behavior counts as acceptance, then express it in executable tests.
- **TDD:** observe a meaningful failing test, implement enough to pass, then refactor when needed and rerun tests.
- **Assertion First:** independently specify, examine and approve the expected outcomes before executing tests and before business implementation.
- **BDD:** describe behavior through scenarios; a useful alternative, not selected here.
- **Test-after:** implement first, then author tests; not the chosen process for this comparison.

The Standard strategy sets verification expectations; it is distinct from the test ordering methodology. Strict guards and plan approval support decisions but cannot replace human review. The custom combination here is our workshop practice, not a claim about every AI-DLC default.
