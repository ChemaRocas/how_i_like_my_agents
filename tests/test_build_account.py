"""
global/build_account.py: the text and ZIPs hold everything that goes to my Claude account,
and nothing on the "Only Code" list. It always writes to a test folder here.
"""

import shutil
import zipfile

import pytest

from conftest import REPO, run_script
from test_account_setup import account_skills, only_code_paths

BUILD = REPO / "global" / "build_account.py"


@pytest.fixture
def account(tmp_path):
    """The folder a run writes."""
    result = run_script(BUILD, "--out", tmp_path)
    assert result.returncode == 0, result.stderr
    return tmp_path / "claude_account"


def test_the_text_has_every_general_instruction_and_no_only_code_one(account, sources):
    text = (account / "instructions.txt").read_text(encoding="utf-8")
    only_code = only_code_paths()
    for folder, name in sources:
        relative = f"{folder}/{name}.md"
        content = (REPO / "global" / relative).read_text(encoding="utf-8").strip()
        goes_to_account = relative not in only_code
        assert (content in text) == goes_to_account, relative


def test_rule_a_comes_before_rule_b(account):
    text = (account / "instructions.txt").read_text(encoding="utf-8")
    assert text.index("# Rule A") < text.index("# Rule B")


def test_there_is_one_zip_per_account_skill(account):
    assert {path.stem for path in account.glob("*.zip")} == {skill.name for skill in account_skills()}


@pytest.mark.parametrize("skill", account_skills(), ids=lambda path: path.name)
def test_a_zip_holds_the_skills_folder_with_the_same_content(account, skill):
    """Claude refuses a ZIP with loose files: the skill's folder must be the top level."""
    with zipfile.ZipFile(account / f"{skill.name}.zip") as archive:
        assert {name.split("/")[0] for name in archive.namelist()} == {skill.name}
        assert archive.read(f"{skill.name}/SKILL.md") == (skill / "SKILL.md").read_bytes()


def test_a_zip_from_an_earlier_run_is_removed(account, tmp_path):
    """A skill that stopped going to the account must not be left there to upload."""
    (account / "an-old-skill.zip").write_text("old")
    run_script(BUILD, "--out", tmp_path)
    assert not (account / "an-old-skill.zip").exists()


def test_a_listed_file_that_doesnt_exist_stops_the_run_before_writing(tmp_path):
    copy = tmp_path / "repo" / "global"
    shutil.copytree(REPO / "global", copy)
    renamed = copy / only_code_paths()[0]
    renamed.rename(renamed.with_name(f"renamed-{renamed.name}"))
    result = run_script(copy / "build_account.py", "--out", tmp_path / "out")
    assert result.returncode != 0
    assert only_code_paths()[0] in result.stderr
    assert not (tmp_path / "out").exists()


def test_the_output_folder_is_git_ignored():
    """The files are copies: committed, they would go stale next to their source."""
    lines = (REPO / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert "/output/" in lines
