// Renders the redacted CV PDF. The CV text lives in _includes/cv-body.html (shared with the /cv/ page).
// Usage: node _cv_source/render.js $PWD/_cv_source/cv.html "$PWD/assets/cv/<file>.pdf"
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const src = process.argv[2];
  const body = fs.readFileSync(path.join(path.dirname(src), '..', '_includes', 'cv-body.html'), 'utf8')
    .replace(/\{%-? comment -?%\}[\s\S]*?\{%-? endcomment -?%\}\n?/g, '');
  const html = fs.readFileSync(src, 'utf8').replace(/<!-- CV_BODY[^>]*-->/, body);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.setContent(html, { waitUntil: 'load' });
  await p.pdf({ path: process.argv[3], format: 'A4', preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
