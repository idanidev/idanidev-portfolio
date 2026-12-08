#!/usr/bin/env node
// Revisión estática de la web, sin dependencias: node scripts/check-site.mjs
// Falla (código 1) si encuentra:
//  - enlaces o recursos internos que apuntan a ficheros que no existen, o anclas (#id) que no están en la página;
//  - recursos cargados desde otro dominio (scripts, estilos, imágenes, fuentes): la web no depende de terceros;
//  - JSON-LD que no se puede leer;
//  - páginas indexables sin canonical, o con un canonical que no es su propia URL en dvni.dev;
//  - URLs de los sitemaps que no corresponden a ningún fichero, o páginas indexables que no están en ningún sitemap;
//  - un vercel.json que no es JSON válido;
//  - referencias al dominio antiguo (*.vercel.app) fuera de la redirección de vercel.json.
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, relative, dirname, posix } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const DOMAIN = 'https://dvni.dev';
const SKIP_DIRS = new Set(['.git', 'node_modules', '.vercel', '.github', 'scripts']);
// Páginas que no se indexan a propósito (no necesitan canonical ni sitemap).
const NOT_INDEXED = new Set(['404.html', 'insync/404.html']);

const errors = [];
const fail = (file, msg) => errors.push(`${file}: ${msg}`);

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (SKIP_DIRS.has(name)) continue;
    const p = join(dir, name);
    if (statSync(p).isDirectory()) walk(p, out); else out.push(relative(ROOT, p).split('\\').join('/'));
  }
  return out;
}
const files = walk(ROOT);
const fileSet = new Set(files);
const htmlFiles = files.filter(f => f.endsWith('.html'));

// Convierte una ruta del sitio (/insync/, /focvs/en/privacy.html) en el fichero que la sirve, o null.
function resolveSitePath(sitePath) {
  let p = decodeURIComponent(sitePath.replace(/^\/+/, ''));
  if (p === '' || p.endsWith('/')) p += 'index.html';
  if (fileSet.has(p)) return p;
  if (fileSet.has(p + '.html')) return p + '.html'; // Vercel sirve /x como /x.html
  if (fileSet.has(p + '/index.html')) return p + '/index.html';
  return null;
}
// URL del sitio para un fichero HTML (index.html → carpeta con barra final).
const urlFor = f => DOMAIN + '/' + f.replace(/(^|\/)index\.html$/, '$1');

const idsCache = new Map();
function idsOf(file) {
  if (!idsCache.has(file)) {
    const html = readFileSync(join(ROOT, file), 'utf8');
    idsCache.set(file, new Set([...html.matchAll(/\sid\s*=\s*["']([^"']+)["']/g)].map(m => m[1])));
  }
  return idsCache.get(file);
}

const attr = (tag, name) => {
  const m = tag.match(new RegExp(`\\s${name}\\s*=\\s*(?:"([^"]*)"|'([^']*)')`, 'i'));
  return m ? (m[1] ?? m[2]) : undefined;
};

for (const file of htmlFiles) {
  const html = readFileSync(join(ROOT, file), 'utf8');
  const base = '/' + posix.dirname(file) + '/';

  // 1. Enlaces y recursos.
  for (const m of html.matchAll(/<(a|link|script|img|source|use|iframe)\b[^>]*>/gi)) {
    const tag = m[0]; const name = m[1].toLowerCase();
    const rel = (attr(tag, 'rel') || '').toLowerCase();
    const urls = [];
    for (const a of ['href', 'src']) { const v = attr(tag, a); if (v != null) urls.push(v); }
    const srcset = attr(tag, 'srcset');
    if (srcset) for (const part of srcset.split(',')) urls.push(part.trim().split(/\s+/)[0]);

    for (const raw of urls) {
      const url = raw.trim();
      if (!url || /^(mailto:|tel:|sms:|data:|javascript:)/i.test(url)) continue;
      const isExternal = /^(https?:)?\/\//i.test(url) && !url.startsWith(DOMAIN);
      // Un recurso que el navegador descarga solo (no un enlace que el usuario pulsa).
      const isResource = name !== 'a' && !(name === 'link' && /\b(canonical|alternate|me|author|license)\b/.test(rel));
      if (isExternal) { if (isResource) fail(file, `recurso externo <${name}> ${url}`); continue; }

      let path = url.startsWith(DOMAIN) ? url.slice(DOMAIN.length) || '/' : url;
      const hash = path.includes('#') ? path.slice(path.indexOf('#') + 1) : null;
      path = path.split('#')[0].split('?')[0];
      let target;
      if (path === '') target = file; // ancla en la misma página
      else {
        const abs = path.startsWith('/') ? path : posix.normalize(base + path);
        target = resolveSitePath(abs);
        if (!target) { fail(file, `enlace roto ${url}`); continue; }
      }
      if (hash && target.endsWith('.html') && !idsOf(target).has(hash)) fail(file, `ancla inexistente ${url}`);
    }
  }

  // 2. Estilos en línea que tiran de otro dominio.
  for (const m of html.matchAll(/url\(\s*["']?(https?:)?\/\/[^)]*\)|@import\s+["']?(https?:)?\/\//gi)) fail(file, `recurso externo en CSS: ${m[0]}`);

  // 3. JSON-LD.
  for (const m of html.matchAll(/<script[^>]*type=["']application\/ld\+json["'][^>]*>([\s\S]*?)<\/script>/gi)) {
    try { JSON.parse(m[1]); } catch (e) { fail(file, `JSON-LD no válido: ${e.message}`); }
  }

  // 4. Canonical.
  const noindex = /<meta[^>]+name=["']robots["'][^>]+noindex/i.test(html);
  if (!NOT_INDEXED.has(file) && !noindex) {
    const canon = (html.match(/<link[^>]+rel=["']canonical["'][^>]*>/i) || [])[0];
    const href = canon && attr(canon, 'href');
    if (!href) fail(file, 'sin <link rel="canonical">');
    else if (href !== urlFor(file) && href !== urlFor(file).replace(/\.html$/, '')) fail(file, `canonical ${href} no es ${urlFor(file)}`);
  }
}

// 5. CSS: nada de otros dominios.
for (const f of files.filter(f => f.endsWith('.css'))) {
  const css = readFileSync(join(ROOT, f), 'utf8');
  for (const m of css.matchAll(/url\(\s*["']?(https?:)?\/\/[^)]*\)|@import\s+["']?(https?:)?\/\//gi)) fail(f, `recurso externo: ${m[0]}`);
  for (const m of css.matchAll(/url\(\s*["']?(\/[^"')]+)["']?\s*\)/g)) if (!resolveSitePath(m[1])) fail(f, `recurso inexistente ${m[1]}`);
}

// 6. Sitemaps: cada URL existe y cada página indexable está en alguno.
const robots = readFileSync(join(ROOT, 'robots.txt'), 'utf8');
const inSitemaps = new Set();
for (const [, url] of robots.matchAll(/^Sitemap:\s*(\S+)/gmi)) {
  const sm = url.startsWith(DOMAIN) ? url.slice(DOMAIN.length + 1) : null;
  if (!sm || !fileSet.has(sm)) { fail('robots.txt', `sitemap inexistente ${url}`); continue; }
  const xml = readFileSync(join(ROOT, sm), 'utf8');
  for (const [, loc] of xml.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/g)) {
    if (!loc.startsWith(DOMAIN + '/')) { fail(sm, `URL fuera de dvni.dev: ${loc}`); continue; }
    const target = resolveSitePath(loc.slice(DOMAIN.length));
    if (!target) fail(sm, `URL sin página: ${loc}`); else inSitemaps.add(target);
  }
}
for (const f of htmlFiles) {
  if (NOT_INDEXED.has(f) || inSitemaps.has(f)) continue;
  const html = readFileSync(join(ROOT, f), 'utf8');
  if (!/<meta[^>]+name=["']robots["'][^>]+noindex/i.test(html)) fail(f, 'página indexable que no está en ningún sitemap');
}

// 7. vercel.json.
try { JSON.parse(readFileSync(join(ROOT, 'vercel.json'), 'utf8')); } catch (e) { fail('vercel.json', `JSON no válido: ${e.message}`); }
for (const f of files.filter(f => /\.(json|webmanifest)$/.test(f))) {
  try { JSON.parse(readFileSync(join(ROOT, f), 'utf8')); } catch (e) { fail(f, `JSON no válido: ${e.message}`); }
}

// 8. Dominio antiguo.
for (const f of files.filter(f => /\.(html|css|js|mjs|txt|xml|json|webmanifest)$/.test(f) && f !== 'vercel.json')) {
  if (readFileSync(join(ROOT, f), 'utf8').includes('.vercel.app')) fail(f, 'referencia a *.vercel.app (el dominio es dvni.dev)');
}

if (errors.length) {
  console.error(`✗ ${errors.length} problema(s):\n` + errors.map(e => '  - ' + e).join('\n'));
  process.exit(1);
}
console.log(`✓ ${htmlFiles.length} páginas revisadas: enlaces, recursos propios, JSON-LD, canonicals, sitemaps y vercel.json en orden.`);
