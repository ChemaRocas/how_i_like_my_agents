# Where things go

Use this to decide where to save anything meant to last: a rule, an instruction, a skill, a
memory or a fact about me. My repo `how_i_like_my_agents` is the only place general things
are edited. My personal Claude account and each computer's agent folders hold copies of it.

> Almost nothing should be saved only on your computer. The local folders aren't a second
> place to keep things. They're how Claude Code gets its copy of the repo.

**Ask these in order, and stop at the first yes:**

1. **Is it only true on this computer?** Save it by hand in that computer's
   `~/.claude/rules/` (for Codex, below the "local" line in `~/.codex/AGENTS.md`). Anything
   an employer requires goes here, and never in the repo or my personal account.
2. **Is it only about one project?** Save it in that project's repo. Its data and documents
   go in my Google Drive.
3. **Is it general?** Save it in `how_i_like_my_agents`, in `global/`. Then ask how general:
   - **Everything I do with Claude** (chat, Cowork and Code): it goes to my account and to
     every computer.
   - **Only Code** (code, SQL, repos): it goes to every computer, not to my account.

How a new project is set up (folders, permissions, tests) goes in the repo's `skeleton/`. It
reaches only projects created afterwards; the `catch-up-project` skill brings it to older ones.

**Examples:**

| What | My account | `~/.claude/` |
|---|---|---|
| "Explain acronyms the first time" | Yes | Yes, copied by the script |
| `add-reference` skill | Yes | Yes, copied by the script |
| "Write SQL with `AS`" | No | Yes, copied by the script |
| "This Mac is for work and personal projects" | No | Yes, by hand |
| A rule my employer requires | Never | Yes, by hand, on the work computer |
| A research project | No | No: it belongs in its repo and Drive |

"The script" is `global/install.py` in the repo.

## Instructions or memory?

**Ask: would it matter if a session forgot it?**

- **Yes: it's an instruction.** It's something I decided and want followed every time. Its
  text always lives in a file: `global/` if it's general, the project's `AGENTS.md` if it's
  about one project.
- **No: it can be a memory.** It's helpful background that may change or be lost, such as
  where a task stands.

Never keep a rule only in memory. When a memory proves useful for good, suggest moving it to
the right file.

| What | Where |
|---|---|
| "Give me one clear recommendation" | Instructions in my account, copied from `global/` |
| "This project's data lives in Drive" | The project's `AGENTS.md` |
| "We stopped at step 3 of this plan" | Project memory: one project, on one computer |
| "I'm planning a trip in March" | Account memory: my chats |
| My background | `about-me.md` in `global/`, not memory |
| My current job | That computer's `working-on-now.md`, by hand (template in `global/local_templates/`) |

## Before saving

**Before saving anything, ask me where.** This includes memories you would save on your own
initiative. Suggest one place based on this file, say why, and wait for my yes. If you can't
tell which place fits, say so and ask.

If you can't edit the repo from this session, give me the text and the file it belongs in,
and don't save it anywhere else.

## How each place is updated

| Place | How | When |
|---|---|---|
| The repo | You edit it after my go, or I do | First, always; never edit a copy |
| Each computer | Get the latest repo, run `global/install.py --dry-run`, then the real run only when I ask | After any change in `global/` |
| Account: Instructions | I paste the whole new text over the old one | When a general text that goes there changes |
| Account: skills | I upload the new ZIP, removing the old skill first if needed | When that skill changes |
| Account: memory | I review it in Settings > Your Claude > Claude's memory | When something is wrong or out of date |
| Project `AGENTS.md` | You edit it after my go | When that project changes |
| Project memory | You suggest it, I say yes | When something helps the next session |
| Computer-only rules | By hand, on that computer | When that computer's situation changes |

After any change, tell me which copies are now out of date. Sessions already open keep the
old version.

**Why:** 2026-12-03. A skill meant for every device was saved in one computer's folder, and
on that computer my general instructions existed only in the repo, where no new session
loaded them. Each session was deciding by different criteria where to save things.
