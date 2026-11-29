---
name: tailor-resume
description: Tailor the user's resume for one job description by rewriting only the headline, bullets and skills inside their own template, then render a PDF that keeps their exact design and page limit. Use when the user asks to tailor a resume, or for each role in daily-run.
---

# Tailor resume

> Paths: `<toolkit>` is this toolkit's folder and `<home>` is the user's private config folder. Where both are in this app (Claude Code, Claude app, Cursor, Codex) is in `<toolkit>/reference/environments.md`; read it first if unsure.

Inputs: one job description (link or text) and `<home>`: `resume/template.html`, `facts.md`, `style.md`, `preferences.yaml`.

## 1. Plan the edit
- List the posting's top 5 to 8 requirements and the words the posting uses for them.
- For each, find supporting lines in `facts.md`. If there is no truthful support, leave the gap; never invent experience, numbers, tools or scope. Check the "NOT done" section.
- Decide the order of bullets within each role (most relevant first) and which bullets to swap or merge.

## 2. Write content.json
```json
{
  "headline": "short headline in the user's voice, not copied from the posting",
  "bullets": { "<role_id>": ["...", "..."] },
  "skills": { "<key>": "..." }
}
```
- Only include slots that change. Slot ids must match `data-slot` names in the template.
- Follow `style.md`: bullet length, tone, banned phrases. Keep each role's bullet count close to the original so the layout holds.
- Use the posting's terms where they are accurate for the user's work.

## 3. Build and render
```
python3 <toolkit>/scripts/build_resume.py resume/template.html content.json out.html --ban "<each banned character or phrase from style.md>"
node <toolkit>/scripts/render_pdf.js out.html "<Name>_Resume_<Company>.pdf" --page <documents.page_size> --max-pages <documents.max_pages>
```
- If Node or Playwright is not available, use `python3 <toolkit>/scripts/render_pdf.py` with the same arguments, or the manual print steps in `environments.md`.
- If render exits with code 2 (too long), tighten the longest bullets and rebuild. Never shrink fonts or margins.
- Look at the rendered PDF once to confirm nothing wraps badly.
- Save content.json, out.html and the PDF in today's folder: `<home>/<documents.output_dir>/<YYYY-MM-DD>/`.

## 4. Report
Give the PDF path, the new headline, and two or three lines on what changed and why. Mention any requirement the user cannot show, so they can decide whether to apply.
