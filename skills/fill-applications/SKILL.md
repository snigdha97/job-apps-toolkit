---
name: fill-applications
description: Pre-fill online application forms in the user's browser (Playwright, Claude in Chrome or another browser tool), one tab per job, attaching the tailored resume and pasting the drafted answers, and stop before Submit so the user reviews and submits each one. Use when the user asks to fill, prefill or start applications for prepared roles.
---

# Fill applications

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

Needs a browser tool and the resume PDFs. Which one depends on the app (see `environments.md`):
- Claude Code: Playwright MCP (`claude mcp add playwright -- npx @playwright/mcp@latest`).
- Claude desktop or web app: Claude in Chrome, working in the user's own signed-in Chrome. If the extension cannot attach files, fill everything else and ask the user to attach the PDF (give its file name).
- Cursor, Codex and others: the Playwright or browser MCP configured there.
- No browser tool: give the user a copy-ready list of every field and answer per form instead.

## Hard rule
Never click Submit, Apply, Send or any final button. Never create accounts or accept terms that are not a normal part of the application form unless `profile.md` says consents are OK. Stop at the review step and hand over to the user.

## Steps
1. Collect the roles to fill: packets in today's folder with tracker status `drafted`, or the ones the user names.
2. Open one browser window (in Claude in Chrome, a new tab group). For each role, open the application page in its own tab.
3. Fill each form:
   - Contact, links, location, work authorization, notice period and salary from `profile.md`.
   - Upload the tailored PDF for that role (absolute path on the user's disk).
   - Paste written answers from the role's packet exactly as drafted.
   - Self-ID dropdowns from `profile.md`; blank means "I prefer not to say" / "Decline to self-identify".
   - If the site's resume parser overwrote fields, correct them.
   - If a field has no answer in the config, leave it empty and note it.
4. Scroll each form once to check every required field. Do not submit.
5. Report per tab: company, what was filled, anything left for the user (empty fields, captchas, account sign-ins). Update the tracker row to `ready`.
6. When the user says a role was submitted, run `tracker.py <file> update --id <id> --status applied` (this sets a follow-up 7 days out).
