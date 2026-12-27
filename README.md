# cruel-feedback

A Claude Code skill: independent reviewers read a document (`/cruel-feedback pm dev reader`) or, on explicit request, a code branch before its PR (`/cruel-feedback code`). Only findings that survive verification are applied.

Originally by Leonhard; this is a personal, merged copy.

## Install (Windows)

```powershell
git clone git@github.com:Hellsticks96/cruel-feedback.git
powershell -ExecutionPolicy Bypass -File cruel-feedback\install.ps1
```

Then restart Claude Code. The skill folder is linked, so edits in the repo are live and `git pull` updates it. The agent file is copied: **run `install.ps1` again after changing `agents/cruel-reviewer.md`.**

## Models

Reviewers and verifiers do not inherit the main session's model.

| Who | Model | Where to change it |
| --- | --- | --- |
| Reviewers, verifiers | Opus 5.5 | `model:` in `agents/cruel-reviewer.md`, plus the mentions in `SKILL.md` |
| Main session, for the turn you type `/cruel-feedback` | Fable 5.2 | `model:` in `skills/cruel-feedback/SKILL.md`, plus the mentions there |

For one run only: `--reviewer-model opus|sonnet|haiku|fable`.

## Light or panel

A panel starts one agent per role. `--light` lets one agent cover all roles, for about the cost of a single reviewer: good for short internal documents. Contracts, code repos as sources and very large documents always get a panel.

A second review of the same document in the same session remembers what you already decided and does not raise it again.

## Requirements

Git Bash on Windows (comes with Git). Word files need Python 3 or pandoc.

## Reviewers

| Reviewer | Reads as | Best for |
| --- | --- | --- |
| `pm` | Client-side IT project manager | Change lists, specs, offers, plans |
| `dev` | Senior developer who has to build against it | Specs, technical docs, deployment guides |
| `reader` | Client reader with no background | Every text that goes out |
| `bio` | Lab scientist who uses the system daily | Life-science projects |
| `decider` | Client-side person who must decide with the document | Decision records, plans, option papers, overviews |
| `interviewee` | Someone who was interviewed and reads the result | Summaries and reports built from interviews |
| `security-and-privacy` | Security and data-protection reviewer | Technical documents, anything with code or config as sources |
| `intent` | Checks the branch against its task | Code mode only, runs automatically |
| `"any role in quotes"` | Ad-hoc persona | Gaps such as legal, accessibility, finance |

To add one, create `skills/cruel-feedback/reviewers/<name>.md` with the same sections as the others.

## Fit log

Each run appends one generic line to `skills/cruel-feedback/fit-log.md`, so it shows up as a change in git; commit it now and then. Never put client material in this repo.
