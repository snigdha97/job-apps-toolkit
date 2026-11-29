---
name: draft-answers
description: Draft application form answers (why this company, why this role, experience questions, short essays) in the user's own plain voice, using only their facts bank and style rules. Use when an application form has written questions, or for each role in daily-run.
---

# Draft answers

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

Inputs: the job description, the form's actual questions (read the application page when possible), and `facts.md`, `style.md`, `profile.md`, `preferences.yaml` from `<home>`.

## Rules
- Answer the exact question asked, at the length the form allows.
- Use only facts from `facts.md`. Name concrete work and results.
- Connect the role to the user's own experience. Do not restate what the company does or praise its mission.
- Follow `style.md`: banned characters, banned phrases, tone, length. After drafting, re-read and rewrite any sentence that sounds generic or machine-written (stacked clauses, "not just X but Y", lists of three adjectives, grand closers).
- Factual fields (salary expectations, notice period, sponsorship, relocation, start date, how did you hear) come from `profile.md`. Use its stated approach for salary questions.
- Voluntary self-ID questions: use `profile.md`; blank means "I prefer not to say". Never guess.
- Cover letters only when `documents.cover_letters` is true or the form makes one mandatory; then keep it under 200 words in the same style.
- If a required answer needs information the config does not have, list it as a question for the user instead of guessing.

## Output
Write a packet per role to today's folder: `<Company>_<Title>.md` containing the job description link, location and salary, the resume file name, each question with its drafted answer, and a short "Questions for you" section (only what is genuinely needed). Update the tracker row to `drafted`.
