"""
global/ACCOUNT_SETUP.md and the skills that go to my Claude account.

Claude refuses an uploaded skill whose description is too long, and nothing else in the repo
would notice until the upload fails. Both the limit and the "only Code" list are read from
the guide, so the guide stays the only place to change them.
"""

import re

import pytest

from conftest import REPO

GLOBAL = REPO / "global"
GUIDE = (GLOBAL / "ACCOUNT_SETUP.md").read_text(encoding="utf-8")


def only_code_paths():
    """The entries under the guide's "Only Code" heading, e.g. "skills/gitignore-audit"."""
    section = GUIDE.split("## Only Code", 1)[1].split("\n## ", 1)[0]
    return re.findall(r"^- `([^`]+)`", section, re.M)


def description_limit():
    """The most characters a skill's description may have, as the guide states it."""
    return int(re.search(r"(\d+)\s+characters\s+or\s+fewer", GUIDE).group(1))


def account_skills():
    """Every skill folder that isn't on the "only Code" list."""
    only_code = only_code_paths()
    folders = sorted(path.parent for path in (GLOBAL / "skills").glob("*/SKILL.md"))
    return [folder for folder in folders if f"skills/{folder.name}" not in only_code]


def description(skill):
    """A skill's description as one line, whether it's written on one line or folded (">")."""
    frontmatter = (skill / "SKILL.md").read_text(encoding="utf-8").split("\n---", 1)[0]
    value = re.search(r"^description:(.*?)(?=^\S|\Z)", frontmatter, re.M | re.S).group(1)
    return " ".join(value.split()).removeprefix("> ").strip('"')


def test_the_guide_lists_only_code_entries_and_some_skills_go_to_the_account():
    """Guards the parsing: an empty list would make the checks below pass on nothing."""
    assert only_code_paths()
    assert account_skills()


@pytest.mark.parametrize("entry", only_code_paths())
def test_every_only_code_entry_exists(entry):
    """A file renamed without updating the guide would silently start going to the account."""
    assert (GLOBAL / entry).exists()


@pytest.mark.parametrize("skill", account_skills(), ids=lambda path: path.name)
def test_an_account_skills_description_fits_the_limit(skill):
    text = description(skill)
    assert text
    assert len(text) <= description_limit(), f"{skill.name}: {len(text)} characters"
