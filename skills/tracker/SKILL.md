---
name: tracker
description: Track every job application in one CSV with statuses, follow-up dates and reminders; show what needs a follow-up today and draft polite follow-up notes for the user to send. Use when the user asks about application status, follow-ups, what they applied to, or to update a role's status.
---

# Tracker

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

File: `<home>/tracker.csv`, managed only through `python3 <toolkit>/scripts/tracker.py <home>/tracker.csv <command>`.

Commands:
- `list [--status applied]`: show rows.
- `due [--date YYYY-MM-DD]`: rows whose follow-up date has arrived and are still open.
- `add --company C --title T --url U --source S --status found|skipped|... --notes N`
- `update --id ID --status S [--follow-up YYYY-MM-DD] [--next-action TEXT] [--notes N]`
- `seen --url U` or `seen --company C --title T`: exit 0 if already tracked.

Statuses: found, skipped, drafted, ready, applied, interviewing, offer, rejected, withdrawn. Marking `applied` sets a follow-up 7 days out. Marking `interviewing` sets next action to interview prep. Closed statuses clear the follow-up.

## Follow-ups
When `due` returns rows:
1. Show them as a short list: company, role, applied date, days since.
2. For each, draft a 3 to 4 sentence follow-up in the user's style (`style.md`) addressed to the recruiter or hiring manager if known. The user sends it; never send anything yourself.
3. After the user says it was sent, set the next follow-up (default 7 days) with `update --follow-up`. After two follow-ups with no reply, suggest marking it closed.

## Status changes from email
If the user has an email tool connected and asks you to, scan for replies from tracked companies (interview invites, rejections) and propose status updates. Apply them only after the user confirms.
