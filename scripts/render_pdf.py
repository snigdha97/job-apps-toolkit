#!/usr/bin/env python3
"""Python fallback for render_pdf.js (same behavior). Needs: pip install playwright && playwright install chromium
Usage: python3 render_pdf.py in.html out.pdf [--page Letter|A4] [--max-pages 1]"""
import argparse, json, os, pathlib, sys
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('out')
ap.add_argument('--page', default='Letter'); ap.add_argument('--max-pages', type=int, default=1)
a = ap.parse_args()
with sync_playwright() as pw:
    kw = {'executable_path': os.environ['CHROME_PATH']} if os.environ.get('CHROME_PATH') else {}
    b = pw.chromium.launch(**kw)
    p = b.new_page()
    p.goto(pathlib.Path(a.inp).resolve().as_uri(), wait_until='load')
    h = p.evaluate('document.documentElement.scrollHeight')
    p.pdf(path=a.out, format=a.page, print_background=True, prefer_css_page_size=True)
    b.close()
ph = 1123 if a.page == 'A4' else 1056
pages = -(-h // ph)
print(json.dumps({'out': a.out, 'contentHeightPx': h, 'pageHeightPx': ph, 'estimatedPages': pages, 'fits': pages <= a.max_pages}))
sys.exit(2 if pages > a.max_pages else 0)
