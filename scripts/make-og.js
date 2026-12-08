// Genera las imágenes para compartir (Open Graph, 1200x630) de la portada, FOCVS, RentalMngr y All1Fit.
// Uso: sirve la web en local (python3 -m http.server 8765) y ejecuta: node scripts/make-og.js
// Necesita Playwright con Chromium (npm i -D playwright && npx playwright install chromium).
const { chromium } = require('playwright');
const SITE = 'http://127.0.0.1:8765';
const R = require('path').resolve(__dirname, '..') + '/';
const fontsCss = `
@font-face{font-family:'Outfit';font-weight:100 900;src:url(${SITE}/fonts/outfit-latin-wght-normal.woff2) format('woff2')}
@font-face{font-family:'Space Mono';font-weight:400;src:url(${SITE}/fonts/space-mono-latin-400-normal.woff2) format('woff2')}
@font-face{font-family:'Space Mono';font-weight:700;src:url(${SITE}/fonts/space-mono-latin-700-normal.woff2) format('woff2')}
*{margin:0;box-sizing:border-box} html,body{width:1200px;height:630px;overflow:hidden}`;

const portfolio = (l) => `<!doctype html><html><head><meta charset="utf-8"><style>${fontsCss}
body{font-family:Outfit;color:#fff;background:
 radial-gradient(circle at 92% 8%,rgba(74,158,255,.35),transparent 40%),
 radial-gradient(circle at 4% 96%,rgba(255,107,74,.28),transparent 38%),
 radial-gradient(circle at 60% 110%,rgba(0,212,255,.18),transparent 40%),#0a0e1a;position:relative}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(0,212,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(0,212,255,.05) 1px,transparent 1px);background-size:60px 60px}
.logo{position:absolute;top:56px;left:80px;font:700 26px 'Space Mono';background:linear-gradient(135deg,#00d4ff,#4a9eff 50%,#ff6b4a);-webkit-background-clip:text;color:transparent}
.dom{position:absolute;top:58px;right:80px;font:400 24px 'Space Mono';color:#8a95b0}
.wrap{position:absolute;left:80px;right:80px;top:150px;display:flex;align-items:center;gap:56px}
.av{width:250px;height:250px;border-radius:50%;border:5px solid #00d4ff;box-shadow:0 0 60px rgba(0,212,255,.45);object-fit:cover;flex-shrink:0}
h1{font-size:76px;font-weight:800;letter-spacing:-2.5px;line-height:1}
.role{font-size:36px;font-weight:600;margin:14px 0 22px;background:linear-gradient(90deg,#00d4ff,#4a9eff 45%,#ff6b4a);-webkit-background-clip:text;color:transparent}
.tags{display:flex;flex-wrap:wrap;gap:12px}
.tags span{font:400 21px 'Space Mono';color:#cde9f5;padding:8px 16px;border:1px solid rgba(0,212,255,.3);background:rgba(0,212,255,.08);border-radius:10px}
.apps{position:absolute;left:80px;right:80px;bottom:52px;display:flex;align-items:center;gap:18px;font-size:24px;color:#8a95b0}
.apps img{width:52px;height:52px;border-radius:12px;box-shadow:0 6px 18px rgba(0,0,0,.5)}
.apps b{color:#fff;font-weight:600}
</style></head><body><div class="grid"></div>
<div class="logo">&lt; iDaniDev /&gt;</div><div class="dom">dvni.dev</div>
<div class="wrap"><img class="av" src="${SITE}/images/idanidev-avatar.webp">
<div><h1>Daniel Benito Díaz</h1><div class="role">Full Stack &amp; iOS Developer</div>
<div class="tags"><span>Angular</span><span>Spring Boot</span><span>Swift</span><span>SwiftUI</span><span>Supabase</span></div></div></div>
<div class="apps"><img src="${SITE}/insync/icono.png"><img src="${SITE}/images/clarity-icon.webp"><img src="${SITE}/images/iturn-icon.webp"><img src="${SITE}/images/all1fit-logo.webp" style="filter:invert(1);background:#fff">
<span><b>${l === 'es' ? '4 apps en el App Store' : '4 apps on the App Store'}</b> · ${l === 'es' ? '5 años de experiencia full-stack' : '5 years of full-stack experience'}</span></div>
</body></html>`;

const focvs = (l) => `<!doctype html><html><head><meta charset="utf-8"><style>${fontsCss}
body{background:#0e1116;color:#ecebe6;font-family:Outfit;display:flex;flex-direction:column;justify-content:center;padding:0 110px;
 background-image:radial-gradient(circle at 80% 20%,rgba(143,201,191,.16),transparent 45%)}
.mark{font-weight:300;font-size:40px;letter-spacing:.45em;color:#8fc9bf;margin-bottom:46px}
h1{font-size:64px;font-weight:600;line-height:1.12;letter-spacing:-1.5px;max-width:960px}
p{font-size:28px;color:#a8adb3;margin-top:30px;max-width:900px;line-height:1.4}
.dom{position:absolute;bottom:52px;right:110px;font:400 22px 'Space Mono';color:#a8adb3}
</style></head><body><div class="mark">FOCVS</div>
<h1>${l === 'es' ? 'No te prohíbe el móvil.<br>Te devuelve la decisión.' : 'It doesn’t ban your phone.<br>It gives you back the choice.'}</h1>
<p>${l === 'es' ? 'Respiras, ves tus Recordatorios pendientes y decides. Sin cuenta, sin servidor, sin rastreo.' : 'Breathe, see your pending Reminders and decide. No account, no server, no tracking.'}</p>
<div class="dom">dvni.dev/focvs</div></body></html>`;

const rental = () => `<!doctype html><html><head><meta charset="utf-8"><style>${fontsCss}
body{background:#14181a;color:#e8eced;font-family:Outfit;display:flex;align-items:center;gap:70px;padding:0 100px;
 background-image:radial-gradient(circle at 85% 15%,rgba(111,195,210,.16),transparent 45%)}
img{width:230px;height:230px;border-radius:52px;box-shadow:0 24px 60px rgba(0,0,0,.55)}
h1{font-size:78px;font-weight:700;letter-spacing:-2px}
p{font-size:32px;color:#a9b3b6;margin-top:14px;line-height:1.35;max-width:640px}
.dom{position:absolute;bottom:48px;right:100px;font:400 22px 'Space Mono';color:#6fc3d2}
</style></head><body><img src="${SITE}/images/rentalmngr-icon.webp"><div><h1>RentalMngr</h1>
<p>El alquiler por habitaciones, sin hojas de cálculo: inquilinos, cobros, gastos y contratos en PDF.</p></div>
<div class="dom">dvni.dev/rentalmngr</div></body></html>`;

const all1fit = () => `<!doctype html><html><head><meta charset="utf-8"><style>${fontsCss}
body{background:#0a0a0a;color:#f5f5f4;font-family:Outfit;display:flex;align-items:center;gap:80px;padding:0 100px;
 background-image:radial-gradient(ellipse 60% 70% at 85% 10%,rgba(255,159,67,.22),transparent 70%)}
.logo{height:74px;margin-bottom:34px}
h1{font-size:62px;font-weight:800;letter-spacing:-2px;line-height:1.06}
h1 span{color:#ff9f43}
p{font-size:29px;color:#a3a3a3;margin-top:22px;line-height:1.35;max-width:620px}
.phone{flex-shrink:0;width:250px;height:542px;border-radius:40px;padding:8px;background:#1c1c1e;border:3px solid #2e2e30;box-shadow:0 30px 80px rgba(0,0,0,.9)}
.phone img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:32px}
.dom{position:absolute;bottom:40px;left:100px;font:400 22px 'Space Mono';color:#ff9f43}
</style></head><body><div><img class="logo" src="${SITE}/all1fit/logo.png">
<h1>Tus RM, tus WODs y tu Tabata. <span>En una app.</span></h1>
<p>CrossFit y entrenamiento híbrido en el iPhone y el Apple Watch.</p></div>
<div class="phone"><img src="${SITE}/images/all1fit-screenshot.webp"></div>
<div class="dom">dvni.dev/all1fit</div></body></html>`;

const jobs = [[portfolio('es'), 'images/og-cover.jpg'], [portfolio('en'), 'images/og-cover-en.jpg'], [focvs('es'), 'focvs/og.jpg'], [focvs('en'), 'focvs/og-en.jpg'], [rental(), 'rentalmngr/og.jpg'], [all1fit(), 'all1fit/og.jpg']];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto(SITE + '/404.html'); // mismo origen que las fuentes: si no, CORS las bloquea
  for (const [html, out] of jobs.filter(([, o]) => !process.argv[2] || o.includes(process.argv[2]))) {
    await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(async () => { await document.fonts.ready; const ok = [...document.fonts].filter(f => f.status === 'loaded').length; if (!ok) throw new Error('fuentes sin cargar'); });
    await p.screenshot({ path: R + out, type: 'jpeg', quality: 88 });
    console.log(out);
  }
  await b.close();
})();
