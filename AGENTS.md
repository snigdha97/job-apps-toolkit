# Job Application Toolkit: instructions for AI agents

This repository is a job search and application toolkit. It works in Cursor, Codex, Gemini CLI,
Claude Code and any agent that reads AGENTS.md. The instructions for each task are in
`skills/<name>/SKILL.md`. They are the single source of truth; follow them exactly.

## Paths
- `<toolkit>` in any skill means **this repository's root**.
- `<home>` means the user's private config folder: `$JOB_SEARCH_HOME` if set, otherwise `~/job-search/`.
  It must live outside this repository. Never write personal data (contact details, visa status,
  self-ID answers, salary) into this repository.
- More detail, including which browser tool to use: `reference/environments.md`.

## Which skill to follow
| When the user asks to... | Read and follow |
|---|---|
| set up, get started, change job boards or preferences | `skills/setup/SKILL.md` |
| get today's applications, run the daily search | `skills/daily-run/SKILL.md` |
| find or search for jobs | `skills/find-jobs/SKILL.md` |
| tailor a resume for a job | `skills/tailor-resume/SKILL.md` |
| answer application questions | `skills/draft-answers/SKILL.md` |
| fill or prefill application forms | `skills/fill-applications/SKILL.md` |
| check status, follow-ups, update a role | `skills/tracker/SKILL.md` |
| prepare for an interview | `skills/interview-prep/SKILL.md` |

When a skill says "run the X skill", read `skills/X/SKILL.md` and follow it.
If `<home>` has no config, start with setup.

## Requirements
Python 3, Node 18+, Playwright with Chromium (`npm i -g playwright && npx playwright install chromium`).
For form filling and signed-in boards, configure a Playwright or browser MCP server in your tool.

## Rules that always apply
- Never submit an application, click Apply, Easy Apply, Save or Send, or message anyone. Stop at review.
- Search only the job boards the user approved in `<home>/boards.yaml`.
- Use only facts from `<home>/facts.md`. Never invent experience, numbers or tools.
- Follow `<home>/style.md`, including banned characters and phrases.
- Change only the marked slots in the resume template; never fonts, sizes, colors or layout.

## Working on the toolkit itself
- Edit skills only in `skills/`. `dist/` is generated: run `python3 tools/build_claude_app_skill.py`.
- Keep skills generic. Anything about one person belongs in their config, not in a skill.
- Add job boards in `reference/job_boards.yaml`.
