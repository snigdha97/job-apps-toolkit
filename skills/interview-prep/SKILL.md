---
name: interview-prep
description: Build a per-company interview prep sheet when a role reaches the interview stage, covering the company and product, the role's likely focus, stories from the user's own facts mapped to likely questions, and questions to ask. Use when the user says they have an interview, or a tracker row moves to interviewing.
---

# Interview prep

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

Inputs: the tracker row, the job description and the role's packet (in the day folder where it was prepared), and `facts.md`, `style.md` from `<home>`. Ask the user for the interview stage, interviewer names and titles if known, and the date.

## Research (public sources only)
- Company: what it sells, to whom, business model, recent news and funding, competitors.
- Product area the role sits in: recent launches, docs, pricing, public roadmap or engineering blog posts.
- Interviewers (if given): public role and background, to tailor examples. Do not dig into personal life.
- Interview process: public reports of the company's process for this role type, marked as unverified.

## Prep sheet
Write `<home>/interviews/<Company>_<Role>.md` with:
1. One-paragraph company and product summary in plain words.
2. What the role most likely needs in the first 6 months, based on the posting.
3. Likely questions for this stage (product sense, execution, technical, behavioral, role-specific), 8 to 12 total.
4. For each behavioral or experience question, a story from `facts.md` in situation, action, result form, with the real numbers. Flag questions the user has no strong story for.
5. A short "your pitch" (60 to 90 seconds) linking their background to this role.
6. 5 sharp questions to ask, specific to this team and product.
7. Logistics: date, time in the user's time zone, format, who.

Offer a mock interview: ask one question at a time, wait for the user's answer, then give brief, specific feedback. Update the tracker row's next action with the interview date.
