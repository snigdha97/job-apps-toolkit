#!/usr/bin/env python3
"""Generate the Claude desktop/web app skill from the same source as the plugin.

The plugin's skills/ folder is the single source of truth. This script bundles all of
them into ONE uploadable skill (one zip, one upload) for the Claude app:

  dist/claude-app/job-apps-toolkit/
    SKILL.md            generated router: when to use which workflow
    workflows/<name>.md each skill's instructions, copied verbatim (frontmatter removed)
    scripts/ reference/ config-templates/ examples/
  dist/job-apps-toolkit-claude-app.zip

Usage: python3 tools/build_claude_app_skill.py
Never edit files under dist/; edit skills/ and re-run.
"""
import json, pathlib, re, shutil, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'dist' / 'claude-app' / 'job-apps-toolkit'
ZIP = ROOT / 'dist' / 'job-apps-toolkit-claude-app.zip'
ORDER = ['setup', 'daily-run', 'find-jobs', 'tailor-resume', 'draft-answers', 'fill-applications', 'tracker', 'interview-prep']

DESCRIPTION = ("Job search and application assistant: finds recent roles on job boards the user approved for "
               "their region, tailors their own resume without changing its design, drafts application answers "
               "in their voice, pre-fills forms in Chrome without submitting, tracks follow-ups, and builds "
               "interview prep. Use when the user asks to set up their job search, find jobs, tailor a resume, "
               "answer application questions, fill applications, check follow-ups, or prepare for an interview.")


def split(md):
    m = re.match(r'---\n(.*?)\n---\n(.*)', md, re.S)
    meta = dict(re.findall(r'^(\w+): (.*)$', m.group(1), re.M))
    return meta, m.group(2).lstrip()


def main():
    plugin = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text())
    if OUT.parent.exists():
        shutil.rmtree(OUT.parent)
    (OUT / 'workflows').mkdir(parents=True)
    rows = []
    for name in ORDER:
        meta, body = split((ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8'))
        (OUT / 'workflows' / f'{name}.md').write_text(body, encoding='utf-8')
        rows.append(f'| {name} | `workflows/{name}.md` | {meta["description"].split(". Use when")[0]}. |')
    for d in ['scripts', 'reference', 'config-templates', 'examples']:
        shutil.copytree(ROOT / d, OUT / d)
    assert len(DESCRIPTION) <= 1024
    skill = f"""---
name: job-apps-toolkit
description: {DESCRIPTION}
---

# Job Application Toolkit (v{plugin['version']})

Pick the workflow that matches the request, read that file, and follow it. When a workflow
says "run the X skill", read `workflows/X.md` and follow it the same way.

| Workflow | File | What it does |
|---|---|---|
{chr(10).join(rows)}

## In this app
- `<toolkit>` means this skill's folder (the one holding this SKILL.md).
- `<home>` (the user's private config) is the folder connected to the desktop app if there is one;
  otherwise the user's files in a Claude Project or uploaded to the chat. Claude cannot change project
  files, so whenever a workflow changes a config file (tracker.csv, boards.yaml, resume/template.html),
  give the user the updated file to download and ask them to replace the old one.
- Run scripts with code execution. For forms and signed-in job boards, use Claude in Chrome.
- Details for every app: `reference/environments.md`.
- If no config exists yet, start with `workflows/setup.md`.

## Always
- Never submit an application, click Apply or Send, or message anyone. Stop at review.
- Use only facts from the user's `facts.md`. Never invent experience or numbers.
- Follow the user's `style.md`, including banned characters and phrases.
"""
    (OUT / 'SKILL.md').write_text(skill, encoding='utf-8')
    with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob('*')):
            if f.is_file():
                z.write(f, f.relative_to(OUT.parent))
    print(f'built {ZIP.relative_to(ROOT)} ({ZIP.stat().st_size // 1024} KB)')


if __name__ == '__main__':
    main()
