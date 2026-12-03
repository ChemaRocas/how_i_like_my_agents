# What goes in my Claude account

For me, or an agent helping me, when my personal Claude account needs to match this repo.
This file is a guide, not a rule: `install.py` doesn't install it. The criteria are in
[general_instructions/where-things-go.md](general_instructions/where-things-go.md).

**Everything in `rules/`, `general_instructions/` and `skills/` goes to my account, except
the list below.** A new general rule or skill is included without editing this file. Add it
to the list only if it's only about Code.

## Only Code: not in my account

- `rules/sql-style.md`
- `rules/positive-conditions.md`
- `rules/no-hardcoded-expectations.md`
- `rules/no-commit-reminders.md`
- `rules/show-me-the-edits.md`
- `general_instructions/personal-repos.md`
- `skills/gitignore-audit`
- `skills/check-docs-contradictions`
- `skills/catch-up-project`

They reach every computer through `install.py`.

## Build the files

From the repo's folder:

```bash
python3 global/build_account.py
```

It reads the list above and writes `instructions.txt` and one ZIP per skill to
`output/claude_account/`. It never connects to my account.

## Instructions: how to update them

Use my **personal** account, never the work one. I paste the text myself.

1. Build the files and copy all of `instructions.txt`.
2. In Claude, open Settings > Your Claude > Instructions.
3. Replace everything in the box with the new text. Never edit the box directly: the next
   paste would erase the change.
4. Open a new chat and ask: *"Without reading any files, which of my instructions did you
   get?"*

If the box refuses the text because of its length, stop and decide what to shorten here in
the repo. On 2026-12-03 Anthropic's pages didn't state a limit.

## Skills: how to update them

1. Run the repo's tests. They check that each description has 200 characters or fewer, the
   limit in Anthropic's help pages on 2026-12-03.
2. Build the files. Each ZIP holds the skill's folder, as the upload expects.
3. In Settings > Capabilities, check that code execution and file creation is on.
4. Open https://claude.ai/customize/skills and upload the ZIP. The app's menus change: on
   2026-12-03 the desktop app listed skills under Plugins > Your plugins > Skills, and its
   Add menu had no option to upload a skill.
5. Turn the skill on, and try it in a new chat or Cowork session.

To replace a skill, upload the new ZIP. If the old one gets in the way, remove it first.

## When I last did it

Update the date after each paste or upload. If a file that goes to my account changed after
that date, the account is out of date.

| What | Last done |
|---|---|
| Instructions | 2026-12-03 |
| `add-reference` | 2026-12-03 |
| `presentation-slide-deck-helper` | 2026-12-03 |
