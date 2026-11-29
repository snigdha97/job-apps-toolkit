---
name: find-jobs
description: Search the user's approved job boards for recent roles that match their preferences, confirm each posting is still open, filter out poor fits and roles already tracked, and return a ranked shortlist. Use when the user asks to find jobs, search for roles, or as the first step of daily-run.
---

# Find jobs

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

Read from `<home>`: `preferences.yaml`, `boards.yaml`, `facts.md`, `tracker.csv`. If any is missing, run the `setup` skill first.

## 1. Search only the approved boards
For each board in `boards.yaml`:
- `search` boards: run web searches built from `query_hint`, the target titles, focus areas and locations. Several narrow queries beat one broad one.
- `api` boards (Greenhouse, Lever): when a promising company is found, read its public postings endpoint to list all its open roles.
- `signin` boards (LinkedIn, Naukri, Instahyre and similar): use the user's own signed-in browser if a browser tool is available. Apply the recency filter from the catalog (for example LinkedIn `f_TPR=r604800`). Only read pages. Never click Apply, Easy Apply, Save, Follow or message anyone.
- Never search boards the user did not approve. If a board fails (blocked, sign-in expired), note it and move on.

Respect `search.posted_within_days`. When a posting shows no date, keep it only if other signals say it is recent.

## 2. Confirm and filter
For each candidate, open the actual posting (company ATS page when possible) and check:
- Still open: the page loads, shows an Apply button or form, and does not say closed or no longer accepting.
- Title and seniority match `target.titles` and not `target.exclude_titles`.
- Location fits `target.locations` and `target.remote`. Watch for remote roles limited to certain countries or states.
- Salary at or above `compensation.floor` when posted (convert currency if needed). If not posted, keep it and flag it unless `skip_if_unlisted` is true.
- Work authorization: if the user needs sponsorship in that country and the posting says no sponsorship, or requires citizenship or a clearance, skip it. If unclear, keep it and flag it.
- Not in `tracker.csv`: `python3 <toolkit>/scripts/tracker.py <home>/tracker.csv seen --url <url>` (also check by company and title). Skip anything already tracked.
- Not in `target.exclude_companies`.

Log every skip with a short reason: `tracker.py <file> add --company ... --title ... --url ... --source <board> --status skipped --notes "<reason>"`. This stops it from coming back tomorrow.

## 3. Rank and return
Score fit against `facts.md` and `target.focus`: how many of the posting's must-haves the user can truthfully show. Prefer direct company postings over reposts.
Return the top `search.max_roles_per_run` roles. For each: company, title, location, salary if posted, link to the real job description, board found on, one line on why it fits, and any flags (no salary, sponsorship unclear, gap in requirements). Add each to the tracker with status `found`.
