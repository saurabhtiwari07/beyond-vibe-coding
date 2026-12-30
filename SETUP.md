# 1. Prepare your environment

## What you need

- Laptop with Windows, macOS or Linux.
- Python 3.12 recommended (this kit was checked with Python 3.12.16).
- Any editor (Kiro IDE, VS Code, or another editor).
- An AI assistant account for live generation. Browser-based chat is sufficient for the manual route.
- About 15 minutes for setup; internet is required for initial downloads, AI access and installing pytest. After installing pytest, reference runs are local and offline.
- Git is optional for participating. Download a ZIP and extract it if you do not use Git.

Install Python from <https://www.python.org/downloads/> or your OS-supported installer. On Windows, use a normal terminal, and ensure Python is available in PATH (during installation if appropriate). Avoid a managed organization's restrictions; ask the facilitator for an approved machine instead.

## Step 1: Open the repository folder

Extract the ZIP. In your terminal, change into the extracted `beyond-vibe-coding-workshop` directory (or the folder containing this file). Check that `requirements.txt` is present.

### Windows (PowerShell)

```powershell
Get-Location
Get-ChildItem
py -3.12 --version
```

If `py` is not installed but `python --version` succeeds and reports a suitable Python, use `python` instead of `py -3.12` below.

### macOS / Linux (terminal)

```bash
pwd
ls
python3 --version
```

## Step 2: Create an isolated Python environment

This keeps dependencies for the workshop separate from the rest of your computer. Run the commands from the extracted repository root.

Windows:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest --version
```

macOS / Linux:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m pytest --version
```

Expected: pytest 9.2.0. The pinned direct dependency is the version used for verification. It needs Python 3.10 or newer; use 3.12 for the closest match. If a school-approved package mirror cannot provide this version, consult the facilitator. Installing another compatible pytest version can work, but record the difference rather than claiming an exact reproduction.

Optional activation to shorten commands (Windows PowerShell, subject to local execution policy):

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest --version
```

macOS/Linux:

```bash
source .venv/bin/activate
python -m pytest --version
```

All later examples use `python` to mean this environment's interpreter. If activation is blocked, **do not weaken security settings**. Use the full path to the venv interpreter, or create a new local `.venv` in the exercise folder and run it directly. Installing in a venv does not require administrator access.

## Step 3: Make separate exercise folders

Create an empty folder outside the extracted complete repo for each AI experiment. For example, from your home folder:

PowerShell:

```powershell
mkdir "$HOME\attendance-vibe"
mkdir "$HOME\attendance-aidlc"
```

macOS/Linux:

```bash
mkdir -p "$HOME/attendance-vibe" "$HOME/attendance-aidlc"
```

Use File > Open Folder in your editor to open just the intended exercise folder. Do not open the complete repository in your coding assistant; it contains solutions and results. Copy only the files needed at the current stage. If using the repository's venv, activate it before changing folders or call its interpreter by absolute path. Alternatively create a venv inside each lab and install the pinned version with `python -m pip install pytest==9.2.0`.

## Step 4: Choose an AI workflow

- **Any AI assistant:** no extra framework installation needed. For chat-only assistants, manually copy the proposed code to the exact filename.
- **Kiro + AWS Labs AI-DLC:** follow [03-ai-dlc/installation-guide.md](03-ai-dlc/installation-guide.md) before the session. Check model access and account limits. The workshop does not guarantee any product's free quota.
- **No working AI account/internet:** after the initial exercise, use the local reference replay and record that it is a replay.

## Checkpoint

You can run Python and pytest using the same interpreter. Your independent exercise directory is empty (except optional environment files). You are ready for the initial prompt.

For errors, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md).
