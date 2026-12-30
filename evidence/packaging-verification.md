# Packaging verification

The complete workshop repository was checked locally during preparation.

- The original test suite, supplied vibe-coded and final AI-DLC implementations, match the exact uploaded bytes. The student slide PDF was exported from the unchanged private final presentation. The editable file is excluded from this repository.
- Python 3.12.16 with pytest 9.2.0 successfully reproduced 73 collected cases in five isolated reference executions. The test suite hashes were unchanged, and the copied implementation was restored after the mutation.
- The fresh reference results are 21 passed/52 failed for the packaged first-prompt file, 2/71 for RED, 73/0 for GREEN, 66/7 for the mutant and 73/0 for restored GREEN. The previous slide's historical 20/53 first-prompt count is retained, labelled separately in the guide.
- The three staged handouts were generated and checked for their intended content. The first handout has no tests or answers; the test-reveal handout has no implementation; the AI-DLC handout contains a RED stub and no finished implementations or slide PDF.
- Relative links were checked in the complete Markdown documentation and generated handouts. The student PDF was checked visually on all 11 slide pages, including the optional mutation appendix. The export excludes speaker notes and embedded attachments. The repository ZIP contains the PDF and no editable presentation files.
- Project initialized locally with Git main branch; no remote, publication or commit performed. The full ZIP contains workshop materials only, not .git, virtual environments, caches, editable presentations or speaker notes.

## Limits

Test verification uses the installed Python and pytest in the preparation environment. Windows and macOS setup instructions were checked against documented commands but not executed on those operating systems. Live authentication, installing/upgrading the native AI-DLC runtime, and cloud model generation were not repeated. The official version-specific guides are linked and a manual alternative is provided. We have not assigned a public license and no publication occurred. Test success does not prove all possible behaviors or qualitative requirements.
