# Troubleshooting

| What you see | What it means | What to do |
| --- | --- | --- |
| Python is not recognized | Python interpreter unavailable in your terminal | Install approved Python, restart terminal, try `py -3.12 --version` (Windows) or `python3 --version` (macOS/Linux) |
| `No module named pytest` | pytest not installed in the interpreter you're using | Run the venv interpreter with `-m pip install -r requirements.txt` from the repo, or `-m pip install pytest==9.2.0`. Then use that same interpreter with `-m pytest --version`. |
| PowerShell blocks Activate.ps1 | Local execution policy | Do not lower restrictions just for this; run `.\.venv\Scripts\python.exe -m pytest ...` directly. |
| File/directory not found | Wrong working folder or filename | Run `Get-Location` / `Get-ChildItem` (PowerShell) or `pwd` / `ls` (macOS/Linux). Ensure both exact filenames are present together. |
| `ModuleNotFoundError: attendance` | Module missing or not importable | Ensure `attendance.py` contains Python, not an accidentally saved .txt file. Run pytest from that same folder using `python -m pytest`. |
| `SyntaxError` | Invalid Python (often pasted Markdown fences) | Remove only formatting wrappers, fix the setup/syntax issue, then retest. Record changes. |
| `NotImplementedError` in RED | Intentional stub | Expected during the RED run; do not mistake it for an environment error. |
| Some test cases fail after implementation | Behavior/contract mismatch | Inspect one failure with `python -m pytest test_attendance.py -x -v`. Compare the requirement; correct implementation without changing approved expectations. |
| `ValueError` message regex fails | The message may not identify the violated constraint, or regex may not recognize equivalent wording | Read the requirement and use clear descriptive messages; escalate a genuine equivalent-message issue to human review. |
| Test count differs from 73 | Wrong/modified suite, filters, collection error, or separately generated tests | Run canonical suite without filters, verify file hash and collection via `python -m pytest test_attendance.py --collect-only -q`. |
| `aidlc` command not found | PATH or installation problem | Fully close/reopen the terminal and IDE; inspect official install guidance and `aidlc doctor`. Use the manual route if blocked. |
| AI-DLC flags/menu differs | Release-specific behavior | Read the release's official CLI docs; choose equivalent settings in the interactive workflow. |
| Kiro network interruption | Prompt may have ended before completion | Restore approved connectivity. Check saved artifacts/status and resume the last gate; do not repeat all prompts. |
| AI credits exhausted | Model account limitation | Stop paid generation; demonstrate recorded artifacts/local replay or use the manual route with a permitted assistant. |
| Unexpected approval request | Guard detected a decision or artifact change | Inspect what changed; approve only intended reviewed changes. Never blindly approve or disable a guard to finish. |
| Hash differs | File bytes changed (may be line endings) | Compare to preserved approved copy. Restore canonical version; distinguish formatting/newline differences from changed assertions. Re-run. |

**Remember:** pytest failure is meaningful RED only after successful collection and intentional absence of behavior. Never delete or weaken tests just to show a green summary. Avoid installing unrelated tools, granting broad permissions or entering secrets into prompts.
