# Document mode

For drafts and texts: change lists, mails, specs, concepts, plans, meeting notes.

## 1. Inputs as files

- **Target (the draft):** the named file, or the latest draft in this conversation. A chat draft is written to `inputs/draft.md` verbatim.
- **Sources:** further named paths; otherwise files or mails used earlier in this conversation for the draft (e.g. the client mail being answered, V3 and V4 of a spec). List what you picked in the pre-run line. With no sources, reviewers judge against the givens only, and the report says so.
- **Conversion:** PDF → text with page markers (`pdftotext -layout`, else a short script; check the result is not empty). DOCX → markdown (`pandoc`, else `textutil -convert txt`). Figures the draft refers to: render the pages as PNG only if a reviewer needs them. Reviewers read only the converted files; keep originals untouched.
- **Code repos as sources:** copy only git-tracked files (`git -C <repo> ls-files -z | rsync --files-from=- --from0 …`), minus the secret patterns (SKILL.md rule 7), into `sources/<repo>/`. Smaller than a full copy and without build output or untracked local files.
- **Givens:** `givens.md` in the run folder: the user's stated facts, quoted with date. Add a section "Context (may be wrong)" for anything you inferred, **including conclusions reached earlier in this session** that bear on the draft (e.g. "a later check showed config X is probably not read"), each with where it came from.

## 2. Tier and reviewers

Tier for documents: **high** if it will be signed (contract, offer, specification for signature); **medium** if it goes to a client or partner; **low** if internal. In document mode the tier only decides the OK gates (high: wait before starting and before applying) and the suggested set when no reviewers are named.

- **Named reviewers are final.** The tier never adds or removes any. If the named set looks thin for the document (e.g. a contract without legal), say so in one line of the pre-run block.
- **None named:** suggest by type and wait for OK: short mail → reader; change list or spec → pm + dev + reader (+ a domain persona such as bio); contract or offer → pm + reader + an ad-hoc legal reviewer; technical document going to a client or partner (docs, error lists, deployment guides, anything with code or config as sources) → dev + reader + `security-and-privacy` (secrets, personal data, access). Check `fit-log.md` first: a role reported missing for this kind of document in earlier runs goes into the suggestion.
- **Large verification targets** (more than about 50 items to check against sources, or code repos as sources): split the checking reviewer (usually dev) into 2–4 instances by section, each with its share named in the brief's scope line (IDs `DEV1-n`, `DEV2-n` …). Say so in the pre-run block.
- **Quoted phrase that names a file:** lower-case it and replace spaces with hyphens; if `reviewers/<that>.md` exists (e.g. `"security and privacy"` → `security-and-privacy`), use the file, not an ad-hoc role, and say so in the pre-run block.
- **Ad-hoc reviewer** (unknown name or quoted phrase): write a one-paragraph role from the conversation into `inputs/role-<slug>.md` in the five-section shape, show it in the pre-run block, and use it like a persona file. After the run, offer once to save it as `reviewers/<slug>.md` with general patterns only. If `fit-log.md` shows the same ad-hoc role used or missing in an earlier run, say so in the pre-run block and offer to save it before this run, so the role is written once.
- **Artifact file:** `as <x>`, or guess from the target (mail, change list) and name the guess. No matching file → no artifact file; the brief's task paragraph carries the questions.

## 3. Briefs

Fill `templates/brief.md` once per reviewer. Give absolute paths to: the persona file, the artifact file, `givens.md`, every source, the draft. State the audience (who will read the document) and the language of the draft.

## 4. Launch

All reviewers in ONE message, each with `subagent_type: "cruel-reviewer"`, in the background. Save each report to `reports/<reviewer>.md` as it arrives. A reviewer that errors, hits its turn limit, returns no findings section, or says it did not read the target or a source ("NOT READ", "could not read", "does not exist") is retried once, even if it wrote findings; if it fails again, the run is **incomplete**. **How to retry:** continue the same agent (SendMessage: "Report now from what you checked; first line Coverage …") so its work is kept; start a fresh agent only if continuing fails. A report that arrives this way counts, but its uncovered part does not: see "Partial coverage" in SKILL.md.

## 5. Verify

For every finding, open the quoted place in the source and the draft yourself:

- Confirmed → keep. Wrong or misplaced (e.g. a sentence attributed to the wrong section) → reject with the reason.
- Several reviewers with the same finding → merge, keep all IDs.
- Two verified findings that want incompatible edits → do not apply either; list both under "you decide".
- Findings that contradict a given → reject, unless filed as GIVEN QUESTIONED; those go to the user.
- SOURCE DEFECTS and questioned givens are never applied; they go to the user.

## 6. Apply

Skip this step with `--report-only`; the report then lists the proposed changes instead.

- Text file target: copy it to `<name>.before-review.<ext>` next to the original (if that exists from an earlier run: `<name>.before-review-2.<ext>`, `-3` …; never overwrite a backup), then edit the original in one pass with all verified, non-conflicting findings.
- **Many changes (more than about 20):** first a dry run that checks every anchor (the exact old text) occurs exactly once in the file; fix or drop any anchor that does not, then write all changes in one pass. Recount anything the document states about itself (number of items, pages) afterwards.
- **OK gate for many changes to an outgoing document:** at medium tier (goes to a client or partner) with more than about 20 changes, show the list of changes (one line each) and wait for OK before writing.
- PDF/DOCX target: write `<name>.reviewed.md` next to it and say that the original was not changed.
- Chat draft: return the full corrected text as one plain code block.
- High tier (documents for signature): show the list of changes and wait for OK before writing.

## 7. Report

As in SKILL.md. Count before → after lines per change; keep it to what changed and why.
