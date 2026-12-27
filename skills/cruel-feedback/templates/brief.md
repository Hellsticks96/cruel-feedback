# Brief template

Fill every `{…}`. Keep it short: the reviewer reads the files itself. Never paste document or diff content into the brief.

---

You are reviewing {what: e.g. "a German change list between V3 and V4 of a specification" / "a client mail draft" / "a code branch before its PR"} before {where it goes: e.g. "it is sent to the client"}. You are read-only.

**Context:** {project, parties, why this exists — 2–4 sentences, no confidential detail beyond what the task needs}. Audience: {who will read the result}. Draft language: {German/English}.

**What a good result must be:** {e.g. "contain ONLY changes, be complete, and be accurate (no claims V4 doesn't make, no wrong 'Bisher' quotes of V3)" / "answer the client's questions, promise nothing not agreed" / "deliver the ticket's behaviour and nothing else"}.

**Read first, in this order:**
1. Your role: {abs path to reviewers/<name>.md or inputs/role-<slug>.md; light run: all role files, one per line}
2. What to check for this kind of document: {abs path to artifacts/<x>.md, or "none"}
3. Givens (true, do not contradict): {abs path to givens.md}
4. Sources, in full: {abs paths, one per line}
5. Only then the draft: {abs path}

Read every source in full and form your own view before you open the draft. Do not assume the draft is right, and do not invent problems either: if a category is fine, write "none".

{light run only:}
You cover all the roles above in one review. Go through the draft once per role, with that role's checks and blind spots; do not blend them into one general opinion. Report each finding once, under the prefix of the role it fits best. Only if something about money, access, personal data or a binding commitment could NOT be settled from the files you have, and a specialist would have to look at it, add a line starting `ESCALATE:` after the Coverage line, naming the open question. A problem you could settle is a normal finding, not an escalation, however serious; most runs have no such line.

**The bar for a finding:** something goes wrong if the text stays as it is. Name it: who would do, decide, promise, pay, build or believe what wrongly? Judge it as your role would; a client taking a sentence the wrong way counts. If you cannot name it, leave the finding out. Do not report:
- wording, style or layout that nobody would misread (tone and length count only where the "what to check" file says so);
- something the document already answers elsewhere: search it first;
- something this audience already knows or can work out from the document;
- additions that would only make the text more thorough, explicit or cautious;
- the same problem twice: report it once and list the places.
The bar removes trivia, not doubts. These always pass:
- a problem you suspect but could not confirm: report it as Suspected, never drop it because you are unsure;
- a value, setting, number or date that does not fit the rest of the document or how the thing works, however small;
- a name, reference or term this audience cannot look up or understand;
- a missing entry in a list that must be complete.
If you are torn between leaving something out and reporting it as a Nit, report the Nit. When a completeness or accuracy rule in the "what to check" file is broken, that is the consequence.

**Report** (English; suggested wording in the draft's language), as plain text:

{documents:}
- MISSING — source quote + where it belongs in the draft
- WRONG — draft quote + the source quote it contradicts + correction
- UNCLEAR — draft quote + the likely misreading + suggested wording
- SOURCE DEFECTS — problems in the source itself, with quote
- GIVEN QUESTIONED — only if your evidence contradicts a given

{code (intent reviewer):}
- Findings with `file:line`, what is wrong, and the scenario (input or state → wrong result), or for a gap: what would break unnoticed
- Tag each Important (blocks), Nit (at most 3) or Pre-existing (not caused by this branch)

For every finding: ID `{PREFIX}-n` (e.g. PM-1), Important or Nit, Verified or Suspected (Suspected: "Assumption: …" + what would confirm it), and `Consequence:` in one sentence. At most about 15 findings; most important first. "none" for an empty category. No praise, no restating.

**First line of your report, always:** `Coverage: <what you checked> of <total> (e.g. "items 1–65 of 148", "all 4 sources, draft in full"; per section if your share has several: "drop list 14 of 14; clean pages 21 of 30"); not covered: <list or "none">`. If you did not read something, say so there.

**Turn budget:** you have a limited number of turns. Stop investigating with about 5 turns left and write the report from what you checked; an unfinished check goes under "not covered", never silently dropped.{scope, only when a reviewer is split: e.g. " Your share: items 1–50 (sections 1–3) only; other reviewers cover the rest." Otherwise leave empty.}
