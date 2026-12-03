"""
Build what I paste and upload to my personal Claude account.

What it does
------------
Claude has no file this script could write to: the account's Instructions are a text box and
its skills are uploaded by hand. So this script only prepares the files, and never connects
to my account. Everything in rules/, general_instructions/ and skills/ is included, except
the "Only Code" list in ACCOUNT_SETUP.md, which is read every time and never copied here.

Pipeline
--------
  1. Read the "Only Code" list, and stop if an entry doesn't exist: a renamed file would
     otherwise start going to the account unnoticed.
  2. Join the instructions into one text.
  3. Make one ZIP per skill.

Output
------
  output/claude_account/instructions.txt     the text to paste
  output/claude_account/<skill>.zip          one per skill to upload

output/ is git-ignored: these are copies, made again whenever they're needed.

Run
---
  python3 global/build_account.py                      (writes to output/)
  python3 global/build_account.py --out /some/folder   (writes there instead, for testing)
"""

import argparse
import re
import sys
import zipfile
from pathlib import Path

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

GLOBAL_DIR = Path(__file__).resolve().parent
GUIDE = GLOBAL_DIR / "ACCOUNT_SETUP.md"
DEFAULT_OUT = GLOBAL_DIR.parent / "output"

# The same two folders install.py reads for instructions.
SOURCE_FOLDERS = ["rules", "general_instructions"]
ONLY_CODE_HEADING = "## Only Code"

# A folder of its own, because old ZIPs in it are deleted on every run.
ACCOUNT_FOLDER = "claude_account"


# --------------------------------------------------------------------------- #
# 1. Read the "Only Code" list
# --------------------------------------------------------------------------- #

def only_code_paths():
    """The entries on the guide's list, e.g. "rules/sql-style.md"; exits if one is missing."""
    _, _, after_heading = GUIDE.read_text(encoding="utf-8").partition(ONLY_CODE_HEADING)
    section = after_heading.split("\n## ", 1)[0]
    entries = re.findall(r"^- `([^`]+)`", section, re.M)
    if not entries:
        sys.exit(f"No list found under '{ONLY_CODE_HEADING}' in {GUIDE}. Nothing was written.")
    missing = [entry for entry in entries if not (GLOBAL_DIR / entry).exists()]
    if missing:
        sys.exit(f"{GUIDE.name} lists files that don't exist: {', '.join(missing)}. "
                 "Fix the list and run this again. Nothing was written.")
    return set(entries)


# --------------------------------------------------------------------------- #
# 2. Join the instructions
# --------------------------------------------------------------------------- #

def heading(text):
    """The first "# " heading of a text (used for the order: Rule A before Rule B)."""
    return next((line[2:].strip() for line in text.splitlines() if line.startswith("# ")), "")


def instruction_files(only_code):
    """Every instruction file that goes to the account."""
    return [
        path
        for folder in SOURCE_FOLDERS
        for path in sorted((GLOBAL_DIR / folder).glob("*.md"))
        if f"{folder}/{path.name}" not in only_code
    ]


def instructions_text(files):
    """All the instructions as one text, ordered by heading."""
    texts = [path.read_text(encoding="utf-8").strip() for path in files]
    return "\n\n".join(sorted(texts, key=heading)) + "\n"


# --------------------------------------------------------------------------- #
# 3. Make the ZIPs
# --------------------------------------------------------------------------- #

def skill_folders(only_code):
    """Every skill folder that goes to the account."""
    folders = sorted(path.parent for path in (GLOBAL_DIR / "skills").glob("*/SKILL.md"))
    return [folder for folder in folders if f"skills/{folder.name}" not in only_code]


def zip_skill(folder, destination):
    """Write a ZIP whose top level is the skill's folder, as Claude's upload expects."""
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob("*")):
            is_content = path.is_file() and not path.name.startswith(".")
            if is_content:
                archive.write(path, path.relative_to(folder.parent))


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #

def parse_args():
    """The command-line options."""
    parser = argparse.ArgumentParser(description="Build what I paste and upload to my Claude account.")
    parser.add_argument("--out", help=f"folder to write to (default: {DEFAULT_OUT})")
    return parser.parse_args()


def main():
    """Build the text and the ZIPs, then say what to do with them."""
    args = parse_args()
    only_code = only_code_paths()
    files = instruction_files(only_code)
    skills = skill_folders(only_code)

    out = (Path(args.out).expanduser() if args.out else DEFAULT_OUT) / ACCOUNT_FOLDER
    out.mkdir(parents=True, exist_ok=True)
    # A ZIP left from a skill that no longer goes to the account could be uploaded by mistake.
    for old_zip in out.glob("*.zip"):
        old_zip.unlink()

    text = instructions_text(files)
    (out / "instructions.txt").write_text(text, encoding="utf-8")
    print(f"instructions.txt: {len(files)} files, {len(text):,} characters")
    for folder in skills:
        zip_skill(folder, out / f"{folder.name}.zip")
        print(f"{folder.name}.zip")

    print(f"\nLeft out (only Code): {', '.join(sorted(only_code))}")
    print(f"\nWritten to {out}")
    print(f"Nothing was sent to Claude. To paste and upload: {GUIDE}")


if __name__ == "__main__":
    main()
