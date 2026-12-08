// Genera los PDF del CV a partir de /cv/ y /cv/en/ (lo que se ve es lo que se imprime).
// Uso: sirve la web en local (python3 -m http.server 8765) y ejecuta: node scripts/make-cv-pdf.js
// Necesita Playwright con Chromium.
const { chromium } = require('playwright');
const SITE = 'http://127.0.0.1:8765';
const R = require('path').resolve(__dirname, '..') + '/';
const jobs = [['/cv/', 'cv/daniel-benito-cv.pdf', 'Daniel Benito Díaz · CV'], ['/cv/en/', 'cv/daniel-benito-cv-en.pdf', 'Daniel Benito Díaz · Résumé']];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [url, out] of jobs) {
    await p.goto(SITE + url, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.emulateMedia({ media: 'print' });
    await p.pdf({ path: R + out, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
    console.log(out);
  }
  await b.close();
})();
