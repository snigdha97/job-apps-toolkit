#!/usr/bin/env python3
r"""Fill a tailored resume into the user's own HTML template, changing only marked slots.

Usage:
  python3 build_resume.py TEMPLATE.html CONTENT.json OUT.html [--ban "CHARS_OR_PHRASES" ...]

Slots in the template (added once by the setup skill):
  <div data-slot="headline">...</div>          replaced by content["headline"]
  <ul data-slot="bullets:ROLE_ID">...</ul>      replaced by content["bullets"][ROLE_ID] (list of strings)
  <span data-slot="skills:KEY">...</span>       replaced by content["skills"][KEY]
  <span data-slot="summary">...</span>          replaced by content["summary"]

Any slot missing from CONTENT.json keeps its original text. Everything else in the
template (fonts, colors, sizes, layout, contact line) is never touched.
--ban fails the build if any banned character or phrase appears (e.g. --ban "\\u2014").
"""
import argparse, html, json, re, sys


def esc(s):
    return html.escape(s, quote=False)


def replace_slot(doc, slot, inner):
    pat = re.compile(r'(<(?P<tag>\w+)[^>]*\bdata-slot="' + re.escape(slot) + r'"[^>]*>)(.*?)(</(?P=tag)>)', re.S)
    m = pat.search(doc)
    if not m:
        sys.exit(f'slot not found in template: {slot}')
    return doc[:m.start()] + m.group(1) + inner + m.group(4) + doc[m.end():]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('template'); ap.add_argument('content'); ap.add_argument('out')
    ap.add_argument('--ban', action='append', default=[])
    a = ap.parse_args()
    doc = open(a.template, encoding='utf-8').read()
    c = json.load(open(a.content, encoding='utf-8'))

    flat = json.dumps(c, ensure_ascii=False)
    for b in a.ban:
        b = b.encode().decode('unicode_escape') if '\\u' in b else b
        if b.lower() in flat.lower():
            sys.exit(f'banned text found in content: {b!r}')

    if c.get('headline'):
        doc = replace_slot(doc, 'headline', esc(c['headline']))
    if c.get('summary'):
        doc = replace_slot(doc, 'summary', esc(c['summary']))
    for role, items in (c.get('bullets') or {}).items():
        doc = replace_slot(doc, f'bullets:{role}', '\n' + '\n'.join(f'<li>{esc(i)}</li>' for i in items) + '\n')
    for key, val in (c.get('skills') or {}).items():
        doc = replace_slot(doc, f'skills:{key}', esc(val))

    open(a.out, 'w', encoding='utf-8').write(doc)
    print(f'wrote {a.out}')


if __name__ == '__main__':
    main()
