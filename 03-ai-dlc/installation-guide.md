# Optional setup — Kiro IDE + AWS Labs AI-DLC

The workshop's rehearsed AI-DLC implementation ran inside the Kiro IDE. AI-DLC is an engineering methodology; the [AWS Labs workflow repository](https://github.com/awslabs/aidlc-workflows) is an implementation of the methodology. Other supported assistants can run it, and a regular LLM can follow an equivalent manual process.

Installation guidance was checked against the upstream documentation during preparation. The upstream tool changes over time; our original workshop did not record its exact release. **Record your installed version and verify the commands against that release.** We have not reinstalled or re-run a live authenticated Kiro session during packaging.

## 1. Install and sign in to Kiro

1. Download Kiro IDE for your operating system from <https://kiro.dev/downloads/>. On Windows, use its normal user installer if allowed.
2. Install, open the IDE and sign in through its official UI. Check available model access/credits.
3. Install Git from <https://git-scm.com/downloads> if not available; the AI-DLC project may create local Git metadata. Verify `git --version`. Do not create commits, push or configure a remote in the exercise.
4. Open a new terminal and run `python --version` or `py -3.12 --version`, then confirm pytest according to SETUP.md.
5. Create a fresh **attendance-aidlc** folder outside this repository. Do not open the complete workshop answer kit in the agent.

## 2. Install the AWS Labs workflow

Follow the official [Quick Start](https://github.com/awslabs/aidlc-workflows#quick-start) or [installation and lifecycle guide](https://awslabs.github.io/aidlc-workflows/guide/18-install-and-lifecycle/) for your version. For a class, the facilitator should agree on one release if possible, use its published assets (not an unofficial mirror), and rehearse the installation before class.

The upstream native installer is available as PowerShell and shell scripts. Prefer downloading the official release script and inspecting it before executing. The following show the latest stable release URLs; substitute the approved versioned release asset if your facilitator specifies one.

Windows, normal PowerShell (not elevated):

```powershell
Invoke-WebRequest -Uri "https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.ps1" -OutFile "$HOME\aidlc-install.ps1"
notepad "$HOME\aidlc-install.ps1"
# After inspecting and approving, run:
& "$HOME\aidlc-install.ps1"
```

macOS / Linux:

```bash
curl -fsSL https://github.com/awslabs/aidlc-workflows/releases/latest/download/install.sh -o "$HOME/aidlc-install.sh"
less "$HOME/aidlc-install.sh"
# After inspecting and approving, run:
sh "$HOME/aidlc-install.sh"
```

Do not bypass security policy or use administrator privileges just to install. If an institution restricts scripts, use the manual workflow instead. After installing, fully close and reopen Kiro and the terminal so PATH changes are available.

## 3. Configure your disposable project

Open a terminal in the fresh `attendance-aidlc` folder and run:

```sh
aidlc --version
aidlc config
aidlc doctor
```

Choose **Kiro (IDE)** from the interactive harness options. Historical and newer releases have different harness identifiers, so interactive selection is preferred. Current documentation also describes Codex CLI, Claude Code, Cursor, GitHub Copilot, OpenCode and Kiro CLI. Consult the [upstream README](https://github.com/awslabs/aidlc-workflows) to configure a supported alternative rather than guessing its commands.

Inspect the generated project files and hooks before trusting/opening the folder. Trust only a project you created or reviewed. Use supervised execution and read every tool approval; keep work local and do not provide credentials or real student data.

In Kiro, use **File > Open Folder**, select your fresh `attendance-aidlc` folder, open the chat panel, choose the `aidlc` agent from the agent picker (if your release exposes it), and follow [prompts.md](prompts.md).

## 4. Record your setup

Record: OS, Python version, pytest version, AI-DLC version, assistant/model and scope. No personal identifiers, keys or tokens are needed.

If the AI-DLC runtime reports missing prerequisites, resolve them with the official version-specific instructions. If a network interruption happens, first restore connectivity and inspect the saved state before sending the next prompt. Do not start over or authorize duplicate implementation. If you hit a credit limit, use the manual workflow or reference replay.

Official documentation: [AI-DLC documentation](https://awslabs.github.io/aidlc-workflows/), [CLI commands](https://awslabs.github.io/aidlc-workflows/guide/12-cli-commands/), [Kiro install](https://kiro.dev/docs/getting-started/installation/), [Kiro first project](https://kiro.dev/docs/getting-started/first-project/).
