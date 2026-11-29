---
name: setup
description: First-time setup (or re-setup) for the job application toolkit. Interviews the user about their location, target roles and preferences, proposes job boards for their region for one-time approval, converts their own resume into a reusable template, and writes their private config folder. Use when the user says set up, get started, change my job boards, or when another skill finds no config.
---

# Setup

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

Goal: a private config folder that every other skill reads, so nothing about the user is hardcoded.

## 0. Find or create the config folder
- Work out `<home>` for this app from `environments.md`. Locally that is `$JOB_SEARCH_HOME` or `~/job-search/` (confirm with the user). In the Claude web app, files are created here and handed to the user to add to a Claude Project.
- Copy every file from `<toolkit>/config-templates/` that does not already exist. Never overwrite an existing file without asking.
- If the folder sits inside a git repo, check `.gitignore` covers it and warn the user if it does not.
- If config already exists, ask which part to redo (boards, preferences, resume, style) and only redo that part.

## 1. Where they are and where they want to work
Ask in one short message:
- City and country they live in, and time zone.
- Where they want to work: their city, other cities or countries, remote (and remote within which countries).
- Work authorization: where they can work without sponsorship, and where they would need it.

Map the answers to regions in `<toolkit>/reference/job_boards.yaml` (for example Bengaluru -> `india`; Toronto -> `canada`; Berlin -> `europe`; remote anywhere -> add `remote`). Save to `preferences.yaml` (`home`, `regions`, `target.locations`, `work_authorization`).

## 2. Approve job boards once
- Build a proposal: all `global` boards except Glassdoor, plus each chosen region's boards, plus `remote` boards if they want remote roles. Merge and de-duplicate when there are several regions.
- If a region is not in the catalog, propose `global` + `remote` and ask which local boards they use.
- Show the list as a short table: board, what it is good for, whether it needs their signed-in browser. Ask them to keep, drop or add boards. Accept free-text additions (any site with public job pages).
- Write the approved list to `boards.yaml` with today's date in `approved_on`. Each entry gets `id`, `name`, `how`, and a `query_hint` (a ready search such as `site:iimjobs.com "product manager" Bengaluru`).
- Tell them: find-jobs searches only these boards; re-run setup to change them.

## 3. Target roles and limits
Ask for titles, seniority to exclude, focus areas, remote preference, companies to skip, salary floor. Use the local currency and convention for their region (for example INR per year shown as LPA for India; USD per year for the US; GBP for the UK). Set `documents.page_size` to Letter for the US and Canada, A4 elsewhere, unless they say otherwise. Ask whether they want cover letters (default no). Save to `preferences.yaml`.

## 4. Resume template (keeps their exact design)
- Ask for their current resume as PDF, DOCX or HTML.
- Recreate it as a single self-contained HTML file at `resume/template.html` that matches the original exactly: same fonts (with safe fallbacks), sizes, colors, spacing, section order, bullet style and page size. Inline all CSS. No external assets except Google Fonts if the original font is available there.
- Render it with `node <toolkit>/scripts/render_pdf.js resume/template.html resume/template_check.pdf --page <page_size>` and compare it side by side with the original (look at both images). Adjust until a reader could not tell them apart.
- Mark the editable slots, and nothing else:
  - headline or tagline: `data-slot="headline"`
  - summary paragraph if present: `data-slot="summary"`
  - each role's bullet list: `<ul data-slot="bullets:<role_id>">` with short ids like `acme_pm`
  - each skills line's value: `<span data-slot="skills:<key>">`
- Show the user the rendered check PDF and get a yes before moving on.

## 5. Facts bank
Fill `facts.md` from their resume: one line per achievement under each `role_id`, with real numbers. Then ask: anything missing, anything on the resume that overstates, and things they have not done that roles often ask for (so later skills never claim them).

## 6. Profile and style
- Walk through `profile.md` together. Fields left blank are answered "I prefer not to say" (self-ID) or left for the user (everything else). Make clear this file never leaves their machine.
- Ask for writing rules: words or characters they never use, tone, answer length. Add them to `style.md`. Offer their past answers or a writing sample so the style can match their voice.

## 7. Finish
Summarize in a few lines: config folder path, regions, approved boards, page size, and the commands to try next (`find-jobs`, `daily-run`). Create an empty `tracker.csv` by running `python3 <toolkit>/scripts/tracker.py <home>/tracker.csv list`.
