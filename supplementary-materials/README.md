# GenAI Software Engineering — Demo Setup Guide

This is the **only** README you need. One Python environment, one
requirements file, three demos. Follow the steps in order.

```
supplementary-materials/        <- main folder (this README lives here)
├── .env.example               <- shared placeholder template
├── README.md                  <- this file
├── requirements.txt           <- single consolidated requirements file
├── Vibe_Coding_TDD/
│   ├── promt.txt
│   └── test_app.py
├── SDLC_Pipeline/
│   ├── Audio - GenAI For SE Test.wav
│   ├── frontend/               (background.js, manifest.json, sidepanel.html,
│   │                             sidepanel.js, style.css)
│   └── server/
│       └── server.py
└── HITL/
    └── hitl.py
```

> The single `.env.example` is supplied in this folder. Copy it to
> `SDLC_Pipeline/server/.env` and `HITL/.env` before running those demos;
> see Step 2. Keep the template's placeholder unchanged and never commit
> your real keys or local `.env` files.

---

## Step 0 — Install Python 3.12

1. Download Python 3.12 from https://www.python.org/downloads/
2. Run the installer.
   - **Windows:** on the first screen, tick **"Add python.exe to PATH"**
     before clicking Install.
   - **macOS/Linux:** use the official installer or your package manager
     (e.g. `brew install python@3.12`).
3. Verify it installed correctly:

```bash
python --version
```

(On macOS/Linux this may be `python3 --version` instead.) You should see
`Python 3.12.x`.

---

## Step 1 — Create ONE virtual environment for all three demos

Open a terminal **in the main/root folder** (the one containing this
README) and run:

```bash
python -m venv venv
```

Activate it:

```bash
# Windows (Command Prompt)
venv\Scripts\activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```
**terminal error: "running scripts is disabled on this system" /
"cannot be loaded because running scripts is disabled on this system"**

Only run the command below if you actually hit this exact error when
activating the venv in terminal. Do NOT run it otherwise.

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Then activate again:

```powershell
venv\Scripts\Activate.ps1
```

Notes:
- `-Scope Process` makes this apply only to the current terminal window
  — it resets automatically when you close the terminal, so it won't
  change any permanent system setting.
- If you'd rather not touch execution policy at all, just use Command
  Prompt instead of terminal and run `venv\Scripts\activate` there.

Your terminal prompt should now start with `(venv)`. Keep this terminal
open — you'll reuse this same venv for every demo below.

Now install every dependency needed by all three demos, in one shot:

```bash
pip install -r requirements.txt
```

---

## Step 2 — Set up your `.env` files (do this once, before the demos)

Two demos use the Groq LLM API: `SDLC_Pipeline/server/` and `HITL/`.
The supplied `.env.example` is in the supplementary materials root,
not inside either demo. From this folder, copy it to both locations:

Windows (PowerShell):

```powershell
Copy-Item -LiteralPath .env.example -Destination SDLC_Pipeline/server/.env
Copy-Item -LiteralPath .env.example -Destination HITL/.env
```

Windows (Command Prompt):

```bat
copy .env.example SDLC_Pipeline\server\.env
copy .env.example HITL\.env
```

macOS / Linux:

```sh
cp .env.example SDLC_Pipeline/server/.env
cp .env.example HITL/.env
```

Open each new local `.env` file and replace the placeholder with your own
key. The supplied template remains:

```
GROQ_API_KEY=your_groq_api_key_here
```

Create a key at https://console.groq.com/keys if needed. Leave
`.env.example` unchanged. Do not publish actual keys or local `.env`
files. Start each demo from the directory shown in its instructions.

---

# Demo 1 — Vibe_Coding_TDD (Antigravity + Streamlit)

**Goal:** use the Antigravity IDE to generate `app.py` from a prompt, run
it, then test it with pytest.

1. Install the **Antigravity IDE** (not the Antigravity mobile/app
   version) from its official site, and sign in with your Google account.
2. In Antigravity, open the `Vibe_Coding_TDD` folder as your project folder.
3. Open `promt.txt`, copy its entire contents.
4. Open Antigravity's side-panel chat and paste the prompt in, then send
   it. Antigravity will generate `app.py` inside this same
   `Vibe_Coding_TDD` folder.
5. Open a terminal **inside Antigravity** (or any terminal) and run the
   app with Streamlit:

```bash
cd Vibe_Coding_TDD
```

> If you're starting this terminal fresh (not reusing the Step 1
> terminal), activate the venv first — see Step 1's activation commands —
> before running the command below.

```bash
streamlit run app.py
```

6. Streamlit will open a browser tab automatically (or print a local URL
   like `http://localhost:8501` — open it manually if it doesn't).
   Confirm the Password Strength Toolkit works: type a password, check the
   score/criteria, try the common-password warning, and try the
   **Generate Strong Password** button.
7. Stop the app (press `Ctrl+C` in the terminal running Streamlit).
8. Make sure `test_app.py` is **inside** the `Vibe_Coding_TDD` folder
   (next to `app.py`). If it isn't, move it in now.
9. Go back to the main/root folder, activate the shared venv, then come
   back into this folder to run the tests:

```bash
cd ..
```

```bash
# Windows (Command Prompt)
venv\Scripts\activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

```bash
cd Vibe_Coding_TDD
```

```bash
pytest
```

10. All tests should pass. Done with Demo 1.

---

# Demo 2 — SDLC_Pipeline (FastAPI backend + Chrome extension)

**Goal:** run the backend server, load the Chrome extension, and drive the
whole requirements→prototype→tests pipeline from the extension's side
panel.

### 2a. Start the backend

Open a terminal in the main/root folder:

```bash
# activate the venv if this is a new terminal
# Windows (Command Prompt):   venv\Scripts\activate
# Windows (PowerShell):       venv\Scripts\Activate.ps1
# macOS/Linux:                source venv/bin/activate

cd SDLC_Pipeline/server
```

Make sure you already created `.env` in this folder (Step 2) with your
`GROQ_API_KEY`. Then run:

```bash
uvicorn server:app --reload --port 8000
```

Leave this terminal running. Open your browser and visit
`http://127.0.0.1:8000/health` — you should see `{"status":"ok"}`.

### 2b. Load the extension in Chrome

1. Open a new Chrome tab and go to `chrome://extensions`
2. Turn on **Developer mode** (top-right toggle)
3. Click **Load unpacked**
4. Select the `SDLC_Pipeline/frontend` folder (the one containing
   `manifest.json`, `background.js`, `sidepanel.html`, `sidepanel.js`,
   `style.css`)
5. Click the extension's icon in the Chrome toolbar — the side panel opens

### 2c. Using it

- **Text spec:** paste your specification into the textarea, click
  **Generate Requirements**.
- **Audio spec:** choose a `.wav` file (it **must be an actual PCM WAV
  file** — a `.mp3` or `.webm` renamed to `.wav` will not work), leave the
  textarea empty, click **Generate Requirements**. It transcribes the
  audio (needs internet) and then extracts requirements from the
  transcript.
- Then click through, in order: **Generate User Stories → Verify INVEST →
  Generate Prototype → Preview Prototype → Generate Test Cases** — each
  stage depends on the previous stage's output.
- **Preview Prototype** opens the generated mini-app in a new tab using
  mock JSON data (no real backend/database involved, by design).
- **Download Artifact** saves whatever is currently shown in the output
  box as `artifact.txt`. Click it after each stage if you want to keep a
  copy, since each new stage overwrites what's on screen.

When you're done, go back to the backend terminal and press `Ctrl+C` to
stop the server.

---

# Demo 3 — HITL (Human-in-the-Loop requirements pipeline)

**Goal:** run an 11-stage requirements→prototype→test pipeline where you
approve, edit, or regenerate the LLM's output at every stage.

Open a terminal in the main/root folder:

```bash
# activate the venv if this is a new terminal
# Windows (Command Prompt):   venv\Scripts\activate
# Windows (PowerShell):       venv\Scripts\Activate.ps1
# macOS/Linux:                source venv/bin/activate

cd HITL
```

Make sure you already created `.env` in this folder (Step 2) with your
`GROQ_API_KEY`. Then run:

```bash
python hitl.py
```

At each stage, read the generated output and choose:

- `1` — Approve and move to the next stage
- `2` — Edit (describe the change you want, the LLM revises the output)
- `3` — Regenerate (ask the LLM for a completely fresh answer)

When the sprint plan is shown, you'll also be asked to type the **sprint
number** you want to carry through to prototyping and testing.

All stage outputs are saved automatically into `HITL/outputs/`, and the
final working prototype is saved to `HITL/prototype/index.html`. Open that
file in a browser to view the generated prototype.

---

## Troubleshooting

- **"GROQ_API_KEY is not set"** — you're missing (or didn't fill in) the
  `.env` file in that specific folder (`SDLC_Pipeline/server/` or
  `HITL/`). Copy the root `.env.example` as described in Step 2.
- **`streamlit` / `uvicorn` / `pytest` not found** — your venv isn't
  activated in this terminal. Re-run the activation command for your OS
  (Step 1) before running the command again.
- **Audio transcription fails** — only genuine PCM `.wav` files are
  supported; re-export/convert the audio if it's actually an `.mp3` or
  `.webm` file renamed to `.wav`.
- **Chrome extension can't reach the server** — make sure the
  `uvicorn server:app --reload --port 8000` terminal from Demo 2 is still
  running, and that `http://127.0.0.1:8000/health` loads in a browser.
