# Running the toolkit in different apps

The skills are written once and work in three kinds of app. Each skill refers to two
places; this file says where they are in your app.

## `<toolkit>`: where the toolkit's own files are
The folder holding `scripts/`, `reference/` and `config-templates/`.

| App | `<toolkit>` is |
|---|---|
| Claude Code (plugin) | `${CLAUDE_PLUGIN_ROOT}` |
| Claude desktop or web app (uploaded skill) | the skill's own folder (the one with this skill's SKILL.md) |
| Cursor, Codex, Gemini CLI, other agents (AGENTS.md) | the repository root |

## Config folder: where the user's private files are
`profile.md`, `preferences.yaml`, `boards.yaml`, `facts.md`, `style.md`, `resume/template.html`, `tracker.csv`.

| App | Config folder |
|---|---|
| Claude Code, Cursor, Codex, other local agents | `$JOB_SEARCH_HOME` if set, otherwise `~/job-search/` |
| Claude desktop app with a folder on the user's computer connected | that folder |
| Claude web app, or desktop without a connected folder | the user's files in a Claude Project (or files uploaded to the chat). Claude cannot change project files, so at the end of any step that changes a file (tracker.csv, boards.yaml, a new resume template), give the user the updated file to download and tell them to replace the old one in the project. |

If no config is found, run the `setup` skill. Never write the user's profile into a shared place.

## Running scripts
- Claude Code, Cursor, Codex: run them in the terminal. Needs Python 3, Node 18+ and Playwright with Chromium.
- Claude desktop or web app: run them with code execution. `build_resume.py` and `tracker.py` need only Python.
  For PDFs, try `render_pdf.js`; if Node or Playwright is missing, try `python3 <toolkit>/scripts/render_pdf.py` (Playwright for Python).
  If neither works, give the user the HTML file and these steps: open it in Chrome, Print, Save as PDF, Margins: None, Background graphics: on. Check it is one page.

## Browser (reading signed-in boards, filling forms)
| App | Use |
|---|---|
| Claude Code | Playwright MCP (`claude mcp add playwright -- npx @playwright/mcp@latest`), or Claude in Chrome if installed |
| Claude desktop or web app | Claude in Chrome (the Chrome extension), which uses the user's own signed-in Chrome; or the desktop app's built-in browser |
| Cursor, Codex, others | a Playwright or browser MCP server configured in that tool |

If no browser tool is available: skip signed-in boards in find-jobs (say which were skipped), and for
fill-applications give the user a copy-ready list of answers per form instead.

The rule is the same everywhere: read pages and fill fields, never click Submit, Apply, Send, Save or message anyone.
