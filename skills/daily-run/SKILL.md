---
name: daily-run
description: Run the full daily pipeline (check follow-ups, find jobs on approved boards, tailor a resume and draft answers for each strong match) and deliver ready-to-review application packets. Use when the user asks for their daily applications, or from a scheduled task.
---

# Daily run

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

If `<home>` has no config, stop and run `setup`.

1. **Follow-ups:** run the `tracker` skill's `due` check and list anything due today.
2. **Find:** run `find-jobs`. It returns up to `search.max_roles_per_run` confirmed-open matches and logs skips.
3. **Prepare each match:** run `tailor-resume`, then `draft-answers`. Everything goes in `<home>/<output_dir>/<YYYY-MM-DD>/`.
4. **Deliver:** one short summary:
   - For each role: company, title, location, salary if posted, job description link, resume PDF path, packet path, flags, and questions for the user.
   - Follow-ups due today.
   - Boards that failed (blocked or signed out) so the user can fix them.
   Do not include a long digest of every role seen; skipped roles are already in the tracker.
5. **Never submit or send anything.** Offer `fill-applications` for the roles the user picks.

## Scheduling
- Claude desktop or web app: create a scheduled task in the app (if available) with the prompt "Run my daily job applications", or just ask each morning.
- Cursor, Codex: run on demand, or schedule the tool's CLI with cron if it has one.
- Claude Code: `/loop 24h /job-apps-toolkit:daily-run`, or a scheduled task or cron entry that runs `claude -p "/job-apps-toolkit:daily-run"` at the time the user picks, in their time zone from `preferences.yaml`.
- Signed-in boards (LinkedIn, Naukri) need the user's browser, so schedule on their own computer or skip those boards in cloud runs and say so.
