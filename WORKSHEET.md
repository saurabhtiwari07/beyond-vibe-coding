# Student worksheet

Complete during the workshop. No real student records or account information.

## Setup

- OS / Python / pytest:
- Assistant / model (if known):
- AI-DLC version (if used):
- Route: native AI-DLC / manual equivalent / reference replay
- First prompt exactly as provided? (Yes/No; explain differences.)

## Record your actual results

| Stage | Suite / cases | Passed | Failed | Error / skipped (if applicable) |
| --- | --- | --- | --- | --- |
| Original first-prompt solution | Shared canonical suite | | | |
| RED (no business implementation) | Shared canonical suite | | | |
| After implementation | Shared canonical suite | | | |
| Optional code mutation | Shared canonical suite | | | |
| Optional restored run | Shared canonical suite | | | |

Test SHA-256 before implementation:  
Test SHA-256 after implementation:  
Identical?  

## Discussion

1. Which assumptions did your first solution make? Name three.
2. Which valid and invalid inputs did you test? Why are 75% and 74.95% interesting?
3. Did the first solution pass every test? Which failures show business-rule gaps versus signature or documentation differences?
4. What benefit came from reviewing requirements before coding? What cost did the process add?
5. What is the difference between ATDD, TDD and assertion approval?
6. Did your independent test author see the implementation? If yes, how could you isolate the context next time?
7. Why can a green test suite still miss a fault?
8. Optional mutation: what changed? Which cases fail, and why? What would a surviving mutant tell you?
9. Can you apply the same workflow with a different model or without a native AI-DLC engine?

## Approval record

| Gate | Decision | Evidence / notes |
| --- | --- | --- |
| Requirements | | |
| Assertions | | |
| RED confirmed | | |
| Implementation plan | | |
| Green run and final review | | |

Do not rank classmates or models by pass counts alone. Record the exact prompt, requirements, suite and procedure when interpreting the results.
