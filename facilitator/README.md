# Facilitator guide — live delivery

The workshop focuses on engineering quality, not AWS or Kiro product training. Present from your private editable deck with speaker notes. The repository contains only the slide PDF for students, with the optional mutation slide included as page 11. Slide 10 shows the historical classroom result of 20/73 for the first-prompt run; the supplied reference code rerun during packaging passes 21/73 (52 failures). Explain this distinction if replaying the reference file. The exact reason for the one-case difference is unconfirmed. Do not reveal the test suite or results before students finish the first prompt.

## Before the event

- Download the complete package. Verify Python and pytest, one native AI-DLC setup (if possible), and the reference replay: `python tools/verify_reference.py`.
- Agree on a supported Python / AI-DLC version. Make sure learners have approved network access and account availability if they choose the live AI path. No AWS cloud or GitHub account is required for the lab. Prepare an offline copy.
- Build the staged handouts with `python tools/build_handouts.py`. These do not include the reference solutions or slide PDF. Inspect the files before sharing.
- Keep the full repository, the student PDF with results, and reference sources private until the appropriate point. A public GitHub repository can be discovered before the reveal, so use staged ZIPs or publish/share the link after the initial exercise. Do not put the full answer repo in a student's AI agent workspace.
- Use fictional data and avoid credentials. Prepare one empty folder per exercise.
- The entire earlier native run used most of the free credit allowance and had network/interruption delays. A second full live run in the available allowance is not guaranteed. Use one brief live demonstration plus previously completed artifacts where needed. Do not claim a replay is a fresh live run.

## Recommended session flow (60–90 minutes, adapt to available time)

| Phase | Suggested duration | Slide / action | Release |
| --- | ---: | --- | --- |
| Intro and setup check | 5 min | Slide 1 | Starter handout |
| First prompt | 5–10 min | Slide 2; everyone generates and saves initial file | Starter only |
| Reveal tests and compare | 10–15 min | Slide 3; distribute tests after first versions are saved, run pytest, gather counts | Test-reveal handout |
| Research + methods | 10 min | Slides 4–6; discuss assumptions and configure our engineering process | AI-DLC lab handout after initial counts |
| Requirements + independent tests | 10–15 min | Slides 7–8; discuss approval, sample literal assertion, map requirements | AI-DLC lab handout |
| RED, plan and GREEN | 15–25 min | Slides 9–10; learners follow guided/manual route; replay if native flow is slow | AI-DLC lab handout |
| Optional mutation and questions | 5–10 min | Hidden slide 11, unhide/select for backup only | Full repository when activities are complete |

The Kiro run can take longer than this teaching allocation. Setup/authentication is best done in advance. Have students work in pairs. Keep enough time for the actual initial test execution and discussion.

## Release plan

1. **Starter:** distribute only `workshop-01-starter.zip`. It contains the initial prompt and basic setup only. Do not provide the test file or the complete repo link.
2. **Test reveal:** once everyone saves the first solution, distribute `workshop-02-test-reveal.zip`. Have students copy only the provided `test_attendance.py` beside their own implementation. Collect pass/fail counts, not personal account data. Avoid shaming low scores.
3. **Guided lab:** share `workshop-03-ai-dlc-lab.zip`. This contains the approved policy, independent test suite, setup, interview summaries, gate prompts and reconstructed RED stub; it omits GREEN and vibe reference code/results. Have learners start from a new project and complete the process. Native artifacts remain in their own project. Use the manual path if account setup or credits become a blocker.
4. **After hands-on:** give the complete repository and slide-only PDF (never the editable PowerPoint or speaker notes) for continued practice and offline replay. The optional mutation exercise uses the final code and tests. You can present the measured result rather than spending additional AI credits.

When live results differ, ask what was specified or omitted, which failure is meaningful and what counts as evidence. Do not generalize one example into a model/product benchmark.

## Backup verification and limitations

The provided Python code and unchanged tests are the uploaded artifacts from the workshop; the first-prompt replay result differs by one case from the historical slide, as noted above. The reference stub is reconstructed, and the complete native AI-DLC state/audit directory was not supplied. The replay checks the same behavior and test integrity locally, without claiming to rerun Kiro's orchestration. Use `evidence/` and the student slide PDF for observed outcomes. The generic docstring exception clause is a manual-review opportunity even though its marker test passes.

## Optional live mutation

Use a disposable copy of GREEN only. Change the comparison from >= to >, ask for prediction, run pytest, restore and rerun. Show the 73/0 → 66/7 → 73/0 sequence. No new AI prompt or dependency required. If time is short, show the hidden backup slide and measured log.

See [PUBLISHING.md](PUBLISHING.md) before publishing.
