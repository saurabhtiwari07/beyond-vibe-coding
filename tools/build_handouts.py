#!/usr/bin/env python3
"""Create spoiler-controlled ZIP handouts, without distributing reference answers."""

import argparse
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "facilitator" / "handout-templates"


def bytes_at(path):
    return (ROOT / path).read_bytes()


def add_zip(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "x", compression=ZIP_DEFLATED) as archive:
        for name, data in sorted(content.items()):
            archive.writestr(name, data)
    with ZipFile(path) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != set(content):
            raise RuntimeError(f"Invalid handout: {path}")
    print(f"Created {path.name} ({len(content)} files)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist",
                        help="New output directory (default: dist in repo)")
    out = parser.parse_args().output
    names = ["workshop-01-starter.zip", "workshop-02-test-reveal.zip", "workshop-03-ai-dlc-lab.zip"]
    if any((out / n).exists() for n in names):
        parser.exit(1, "A handout already exists. Choose a fresh --output folder.\n")

    starter = {
        "README.md": (TEMPLATES / "starter.md.template").read_bytes(),
        "prompt.md": bytes_at("01-vibe-coding/prompt.md"),
        "requirements.txt": bytes_at("requirements.txt"),
    }
    reveal = {
        "README.md": (TEMPLATES / "test-reveal.md.template").read_bytes(),
        "test_attendance.py": bytes_at("02-independent-testing/test_attendance.py"),
        "requirements.txt": bytes_at("requirements.txt"),
    }
    lab = {
        "README.md": (TEMPLATES / "ai-dlc-lab.md.template").read_bytes(),
        "attendance.py": bytes_at("reference-solutions/ai-dlc/red/attendance.py"),
    }
    for name in ["SETUP.md", "TROUBLESHOOTING.md", "WORKSHEET.md", "REFERENCES.md", "requirements.txt"]:
        lab[name] = bytes_at(name)
    for folder in ["02-independent-testing", "03-ai-dlc"]:
        for source in sorted((ROOT / folder).iterdir()):
            if source.is_file() and source.suffix in (".md", ".py"):
                lab[source.relative_to(ROOT).as_posix()] = source.read_bytes()
    # Keep links self-contained without making the finished solution visible.
    guide = lab["03-ai-dlc/README.md"].decode("utf-8")
    guide = guide.replace(
        "- **Route C — Offline reference replay:** after the exercise/reveal, follow [../reference-solutions/README.md](../reference-solutions/README.md). Label it a replay rather than a fresh AI-DLC run.",
        "- **Route C — Offline reference replay:** if needed, wait for the facilitator's completed-repository handout. Label it a replay rather than a fresh AI-DLC run.",
    ).replace(
        "the repository's canonical hash is recorded in [../evidence/README.md](../evidence/README.md)",
        "the original approved suite is provided in this handout",
    ).replace(
        "Optional next: [Mutation testing](../04-mutation-testing/README.md).",
        "The facilitator will release the optional extension and reference repository after hands-on.",
    )
    lab["03-ai-dlc/README.md"] = guide.encode("utf-8")
    add_zip(out / names[0], starter)
    add_zip(out / names[1], reveal)
    add_zip(out / names[2], lab)


if __name__ == "__main__":
    main()
