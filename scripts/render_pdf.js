// Render a resume HTML to PDF with Chromium and report whether it fits the page limit.
// Usage: node render_pdf.js in.html out.pdf [--page Letter|A4] [--max-pages 1]
// Needs Playwright with Chromium (npm i -g playwright && npx playwright install chromium),
// or set CHROME_PATH to an installed Chrome/Chromium binary.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const args = process.argv.slice(2);
  const [inp, outp] = args;
  const opt = (k, d) => { const i = args.indexOf(k); return i > -1 ? args[i + 1] : d; };
  const page = opt('--page', 'Letter');
  const maxPages = parseInt(opt('--max-pages', '1'), 10);
  const launch = process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {};
  const b = await chromium.launch(launch);
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  const pageHeightPx = page === 'A4' ? 1123 : 1056;
  await p.pdf({ path: outp, format: page, printBackground: true, preferCSSPageSize: true });
  await b.close();
  const pages = Math.ceil(h / pageHeightPx);
  console.log(JSON.stringify({ out: outp, contentHeightPx: h, pageHeightPx, estimatedPages: pages, fits: pages <= maxPages }));
  if (pages > maxPages) process.exit(2);
})();
