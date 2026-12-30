# Facilitator guide — live delivery

**One repository, one reveal, four hands-on exercises.** Use the private presenter deck with speaker notes. Students use the same [GitHub repository](https://github.com/saurabhtiwari07/beyond-vibe-coding) from slide 3 onward. Do not share separate exercise archives. The repository includes a slide-only PDF, not the editable PowerPoint or notes.

## Before the event

- Ask learners to install Python 3.12 and have an editor and AI assistant ready. If possible, preinstall pytest in an approved virtual environment. No repository access is required for the first prompt.
- Check that the repository and its README are accessible, the slide 3 QR code opens the correct link, and the supplied test file and PDF are available. The repo is public, so students could discover the answers early; ask them not to search for it before the reveal.
- Run `python tools/verify_reference.py` locally using the prepared Python environment. Keep one complete offline copy of the repository in case the network fails. No three separate ZIP distributions are needed.
- Work in pairs if accounts or credits are limited. A native AI-DLC run can take longer than the guided allocation. Use one short live demonstration, the manual route or clearly labelled reference replay for the rest. Do not claim a replay is a new AI-DLC execution.

## Recommended session flow (80 minutes, adaptable)

| Time | Slide / activity | What students do |
| --- | --- | --- |
| 0–5 min | 1: Introduction and setup check | Open their AI assistant and editor only |
| 5–10 min | 2: First prompt | Generate and save original `attendance.py` in a separate folder |
| 10–20 min | 3: Test reveal | Reveal the link/QR once; download or clone the repo, follow Exercise 02, run pytest and record results |
| 20–30 min | 4: Discuss first-prompt outcomes and research | Explain assumptions and compare counts |
| 30–40 min | 5–6: AI-DLC and engineering method | Open Exercise 03, choose native or manual path |
| 40–60 min | 7–9: Guided hands-on | Approve requirements and assertions, establish RED, approve a plan and implement |
| 60–65 min | 10: GREEN comparison | Run unchanged tests, compare hash and results |
| 65–70 min | 11: Optional mutation (hidden backup slide) | Use Exercise 04 if time permits; otherwise discuss |
| 70–80 min | Questions and wrap-up | Finish worksheet, point to the PDF and reference solutions for later practice |

Start the setup check before presenting if possible. If the network or AI-DLC execution slows the workshop, prioritize the first-prompt test reveal and the engineering concepts. Use the captured artifacts and verified results for the remainder.

## Single-link reveal

1. **Slides 1–2:** show only the original attendance prompt. Do not reveal the test file, detailed requirements, reference results or repository link.
2. **Slide 3:** once every participant saves their initial implementation, show the QR and URL. Students can open the README in a browser and download the complete repository once, or clone it. Ask them to follow Exercise 02 and keep original code and supplied assertions unchanged. They should copy only the needed file into their working directory. Collect pass/fail counts and setup errors separately, without grading or shaming.
3. **Slides 4–10:** use the same README and Exercise 03. Students work in a clean `attendance-aidlc` folder, not in the repository itself. Discuss requirements before opening answers. Keep the full repository out of the coding assistant's context, and keep independent test authoring separate from implementation.
4. **After hands-on:** use the repository's PDF and reference solutions for review, and Exercise 04 for optional mutation testing. There is no additional download link to distribute.

## Backup verification and limitations

The original rehearsal first-prompt result was 20 passed/53 failed. The packaged reference file replays as 21 passed/52 failed. Both are recorded; the cause of the one-case difference is unconfirmed. The reference RED stub is reconstructed, and the complete original AI-DLC engine state was not supplied. The replay checks behavior and test integrity, not orchestration history. A generic docstring exception clause remains a manual-review opportunity even though the marker test passes.

## Optional live mutation

Use a disposable copy of GREEN only. Change the comparison from `>=` to `>`, ask for a prediction, run pytest, restore and rerun. Show 73/0, 66/7 and 73/0. No new AI prompt or dependency is required. This tests detection of one specific deliberate defect, not all possible faults.

See [PUBLISHING.md](PUBLISHING.md) before updating the repository.
