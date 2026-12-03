---
name: catch-up-project
description: Compare an existing project with the skeleton in how_i_like_my_agents and propose the improvements it's missing, one at a time. Use when the user asks to catch up a project with the skeleton, or to bring in what new projects get. Not for creating a new project (that's new_project.py).
---

# Catch up a project with the skeleton

A project gets the skeleton once, when it's created. Later improvements to the skeleton don't
reach it. This skill finds what's missing and proposes it. **It edits nothing until the user
gives a go for each change.**

## Step 1: Find both folders

- **The project:** the one the user names, or the one the session is in.
- **The skeleton:** `skeleton/` inside the `how_i_like_my_agents` repo. Look for a folder with
  that name on this computer, in the folder that holds the project first. If there is none,
  or more than one, ask the user. Don't clone or download it.
- Never compare `how_i_like_my_agents` with its own skeleton.

Say which two folders you're comparing, and whether either has uncommitted changes
(`git status --short`). The skeleton on this computer may be behind GitHub: say so, and don't
update it yourself.

## Step 2: Compare, without editing

Go through every file in `skeleton/`, hidden ones included. Allow for the names
`new_project.py` replaces: `my_project`, `my-project` and `My Project` become the project's
own name. Compare `AGENTS.md`, `README.md` and `.gitignore` section by section, because the
project's version is meant to be different.

Read documentation and code only. Never open `.env`, `output/`, `scratch/` or data files.

Put each difference in one group:

| Group | Example | What to do |
|---|---|---|
| **Missing improvement** | A test, a `.gitignore` pattern or a rule the project never got | Propose it |
| **The project's own** | Its description, commands, paths, or a filled-in TODO | Leave it |
| **A decision against the skeleton** | A rule the project changed on purpose, with a date or reason | Leave it, and mention it |
| **Better in the project** | Something general that the skeleton should have | Suggest it for the skeleton |
| **Can't tell** | No sign of whether it was on purpose | Ask |

## Step 3: Report, then stop

Show one numbered table with the missing improvements, most useful first: what it is, the
file, why it helps, and the risk of adding it. Below it, list the other groups briefly. Say
which one you would do first, and wait.

## Step 4: One change at a time

After the user's go for a number, make that change only:

- Add the missing part. Never replace a whole file that the project has changed.
- Use the project's own names, never the placeholders, and don't copy TODOs.
- Run the project's tests. If a new test fails because of the project's existing code, stop
  and say so. Don't weaken the test or change the code to make it pass.
- Report the change, the test result and the next number. Then wait.

Changes to `.gitignore` also need the `gitignore-audit` skill, before reporting them as done.
A suggestion for the skeleton is a change to another repo: it needs its own go.
