// HTML to PDF with headless Chromium (Playwright).
// Usage: node render.cjs <in.html> <out.pdf> [--width 1200px --height 675px] [--wait 300]
// Resolves playwright from the current project first, then from global installs.
const path = require('path');
const { pathToFileURL } = require('url');
const { createRequire } = require('module');

function loadPlaywright() {
  for (const base of [process.cwd() + '/', __filename]) {
    try {
      return createRequire(base)('playwright');
    } catch {}
  }
  console.error('playwright not found: run this from a project that has it, or npm i -g playwright && npx playwright install chromium');
  process.exit(1);
}

const args = process.argv.slice(2);
const opt = (name) => {
  const i = args.indexOf('--' + name);
  return i >= 0 ? args[i + 1] : undefined;
};
const [input, output] = args.filter((a, i) => !a.startsWith('--') && !(i > 0 && args[i - 1].startsWith('--')));
if (!input || !output) {
  console.error('Usage: node render.cjs <in.html> <out.pdf> [--width 1200px --height 675px] [--wait 300]');
  process.exit(1);
}

(async () => {
  const { chromium } = loadPlaywright();
  const width = opt('width');
  const height = opt('height');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: parseInt(width || '1200', 10), height: parseInt(height || '800', 10) } });
  await page.goto(pathToFileURL(path.resolve(input)).href, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const broken = await page.evaluate(() => [...document.images].filter((i) => !i.complete || !i.naturalWidth).map((i) => i.getAttribute('src')));
  console.log('broken images:', JSON.stringify(broken));
  await page.emulateMedia({ media: 'print' });
  await page.waitForTimeout(parseInt(opt('wait') || '300', 10));
  const pdfOpts = { path: output, printBackground: true, preferCSSPageSize: !width };
  if (width) Object.assign(pdfOpts, { width, height, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await page.pdf(pdfOpts);
  await browser.close();
  console.log('wrote', output);
})();
