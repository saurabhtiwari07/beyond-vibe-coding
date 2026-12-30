#!/usr/bin/env python3
"""Rerun the workshop snapshots safely in isolated temporary directories."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TEST = ROOT / "02-independent-testing" / "test_attendance.py"
VIBE = ROOT / "reference-solutions" / "vibe-coding" / "attendance.py"
RED = ROOT / "reference-solutions" / "ai-dlc" / "red" / "attendance.py"
GREEN = ROOT / "reference-solutions" / "ai-dlc" / "green" / "attendance.py"
TEST_SHA256 = "cf44834fe96c1e725af525fb5eaec3eb61208e1bddc028e6ae06e1dc6bb21b4e"
VIBE_SHA256 = "ce7166b07fadf688c6e335140b49ea230c925c669b9e32e74f1979b04034fcb3"
GREEN_SHA256 = "1ca52c38943780f4f6001cea006918f642a334030c992825bd210a28fc030c1b"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_hash(path, expected):
    actual = digest(path)
    if actual != expected:
        raise RuntimeError(f"Unexpected file contents: {path.name}; SHA-256 {actual}")
    return actual


def execute(name, working, passed, failed, implementation_hash):
    """Validate pytest exit code and structured counts, not a printed guess."""
    xml_path = working / "pytest-results.xml"
    xml_path.unlink(missing_ok=True)
    env = os.environ.copy()
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    env.pop("PYTEST_ADDOPTS", None)
    env.pop("PYTEST_PLUGINS", None)
    # Run with the same Python that launched this script. Isolated workdir
    # prevents importing another attendance.py from the repository.
    command = [
        sys.executable, "-m", "pytest", "test_attendance.py", "-q",
        "--tb=no", "-p", "no:cacheprovider", "--junitxml", str(xml_path),
    ]
    run = subprocess.run(command, cwd=working, env=env, text=True,
                         capture_output=True, timeout=120)
    if not xml_path.is_file():
        raise RuntimeError(f"{name}: pytest did not create results.\n{run.stdout}\n{run.stderr}")
    root = ET.parse(xml_path).getroot()
    cases = list(root.iter("testcase"))
    failures = [x for x in cases if x.find("failure") is not None]
    errors = [x for x in cases if x.find("error") is not None]
    skipped = [x for x in cases if x.find("skipped") is not None]
    actual = (len(cases) - len(failures) - len(errors) - len(skipped),
              len(failures), len(errors), len(skipped))
    expected = (passed, failed, 0, 0)
    status = 1 if failed else 0
    if actual != expected or run.returncode != status or len(cases) != 73:
        raise RuntimeError(f"{name}: expected {expected}, got {actual}; "
                           f"exit {run.returncode}\n{run.stdout}\n{run.stderr}")
    verify_hash(working / "test_attendance.py", TEST_SHA256)
    verify_hash(working / "attendance.py", implementation_hash)
    print(f"{name:<25} {passed:>2} passed, {failed:>2} failed (verified)")
    return {
        "stage": name, "passed": actual[0], "failed": actual[1],
        "errors": actual[2], "skipped": actual[3], "exit_code": run.returncode,
        "test_sha256": TEST_SHA256, "implementation_sha256": implementation_hash,
        "failed_cases": [x.attrib.get("name", "") for x in failures],
    }


def prepare(folder, source):
    folder.mkdir()
    shutil.copyfile(TEST, folder / "test_attendance.py")
    shutil.copyfile(source, folder / "attendance.py")
    return folder


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path,
                        help="Optional path for a new JSON verification report")
    args = parser.parse_args()
    try:
        import pytest
    except ImportError:
        parser.exit(2, "pytest is missing. Install requirements.txt in your venv first.\n")
    try:
        verify_hash(TEST, TEST_SHA256)
        verify_hash(VIBE, VIBE_SHA256)
        verify_hash(GREEN, GREEN_SHA256)
        originals = {p: digest(p) for p in (TEST, VIBE, RED, GREEN)}
        results = []
        with tempfile.TemporaryDirectory(prefix="beyond-vibe-workshop-") as tmp:
            work = Path(tmp)
            vibe = prepare(work / "vibe", VIBE)
            results.append(execute("First-prompt reference", vibe, 21, 52, originals[VIBE]))
            red = prepare(work / "red", RED)
            results.append(execute("RED stub", red, 2, 71, originals[RED]))
            green = prepare(work / "green", GREEN)
            results.append(execute("AI-DLC GREEN", green, 73, 0, originals[GREEN]))
            copy = green / "attendance.py"
            original = copy.read_bytes()
            old = b"return 4 * attended >= 3 * total"
            new = b"return 4 * attended > 3 * total"
            if original.count(old) != 1:
                raise RuntimeError("Could not identify exactly one mutation target.")
            try:
                copy.write_bytes(original.replace(old, new, 1))
                results.append(execute("Mutated code", green, 66, 7, digest(copy)))
            finally:
                # Restore even if the mutant test fails unexpectedly.
                copy.write_bytes(original)
            results.append(execute("Restored GREEN", green, 73, 0, originals[GREEN]))
            if results[-1]["implementation_sha256"] != results[2]["implementation_sha256"]:
                raise RuntimeError("Restoration hash does not match original.")
        for path, expected in originals.items():
            verify_hash(path, expected)
        print("All five stages verified. The approved suite and reference sources are unchanged.")
        report = {
            "python": sys.version.split()[0], "pytest": pytest.__version__,
            "suite_cases": 73, "reference_files_unchanged": True, "runs": results,
        }
        if args.json:
            # Never overwrite evidence unintentionally.
            with args.json.open("x", encoding="utf-8") as f:
                json.dump(report, f, indent=2)
                f.write("\n")
            print(f"Report saved to {args.json}")
    except (RuntimeError, OSError, subprocess.TimeoutExpired, ET.ParseError) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")


if __name__ == "__main__":
    main()
