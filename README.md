# dvni.dev · Portfolio de Daniel Benito Díaz

Portfolio de full-stack e iOS, y webs de mis apps. Publicado en **https://dvni.dev** con Vercel.

## Qué hay en cada ruta

| Ruta | Qué es |
|------|--------|
| `/` | Portfolio (`index.html`, `css/`, `js/`, `images/`) |
| `/en/` | Portfolio en inglés, generado desde `index.html` (ver más abajo) |
| `/cv/` | CV en español e inglés (`/cv/en/`), con los PDF para descargar |
| `/all1fit/` | Web de All1Fit, con su política de privacidad (`/all1fit/privacidad.html`) |
| `/clarity/`, `/iturn/` | Soporte y política de privacidad de Clarity e iTurn (`soporte.html`, `privacidad.html`) |
| `/insync/` | Web de InSync, en español e inglés (`/insync/en/`), con guías, privacidad y soporte |
| `/focvs/` | Web de FOCVS, en español e inglés (`/focvs/en/`) |
| `/rentalmngr/` | Web de RentalMngr, con privacidad y soporte |
| `/privacy-policy.html` | Política de privacidad antigua de RentalMngr (se mantiene por los enlaces ya publicados) |

Otros ficheros del sitio: `sitemap.xml` e `insync/sitemap.xml` (los dos declarados en `robots.txt`), `llms.txt` e `insync/llms.txt` (resúmenes para IAs), `404.html`, `.well-known/security.txt` y `site.webmanifest`.

## Probar en local

```bash
./start.sh            # o: python3 -m http.server 8000
```

Y abrir http://localhost:8000. Las rutas de la portada son absolutas (`/css/…`), así que hay que servir la carpeta raíz, no abrir el HTML con doble clic.

## Scripts (`scripts/`)

| Script | Para qué |
|--------|----------|
| `node scripts/check-site.mjs` | Revisa la web: enlaces y anclas internas, nada cargado de otros dominios, JSON-LD, canonicals, sitemaps y `vercel.json`. Sin dependencias; lo corre GitHub Actions en cada PR. |
| `python3 scripts/build-en.py` | Regenera `en/index.html` desde `index.html`. **Ejecútalo cada vez que cambies la portada.** Si un texto español ha cambiado, falla y te dice cuál, para que actualices su traducción en el propio script. |
| `node scripts/make-cv-pdf.js` | Regenera los PDF del CV desde `/cv/` y `/cv/en/`. |
| `node scripts/make-og.js [filtro]` | Regenera las imágenes para compartir (1200x630). |

Los dos últimos necesitan Playwright con Chromium y la web servida en local en el puerto 8765 (`python3 -m http.server 8765`).

## Vercel (`vercel.json`)

- **Dominio**: `idanidev-portfolio.vercel.app` redirige con un 308 a `https://dvni.dev`, conservando la ruta. Las URLs de vista previa no se tocan.
- **Cabeceras de seguridad** en todo el sitio: CSP (solo recursos del propio dominio), `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, HSTS y COOP.
- **Caché**: fuentes un año (`immutable`) e imágenes una semana.
- **`.vercelignore`**: los scripts, el README y `.github/` no se publican.

La CSP permite scripts y estilos inline porque las páginas de InSync los usan. Si alguna página carga algo de otro dominio, hay que añadirlo a la CSP o el navegador lo bloqueará.

## Sin dependencias externas

La web no hace ninguna petición a terceros:

- **Fuentes**: Outfit (variable) y Space Mono en `fonts/`, sacadas de los paquetes `@fontsource-variable/outfit` y `@fontsource/space-mono` (licencia SIL OFL, incluida).
- **anime.js 3.2.2** en `js/vendor/anime.min.js`, sacado del paquete npm `animejs@3.2.2`. Si no carga, la web se ve igual, solo que sin animaciones.
- **Iconos**: sprite SVG de [Lucide](https://lucide.dev) (`lucide-static`, ISC) incrustado al principio de `index.html`. Para añadir uno, copia su `<symbol id="i-nombre">` y úsalo con `<svg class="icon" width="18" height="18" aria-hidden="true"><use href="#i-nombre"/></svg>`.

Para actualizar una de estas piezas, descarga la versión nueva del paquete npm, sustituye el fichero y revisa sus notas de versión.

## Accesibilidad y rendimiento

- Enlace «Saltar al contenido», foco visible y menú móvil con `aria-expanded`, cierre con Escape y foco atrapado mientras está abierto.
- Con «reducir movimiento» activado en el sistema, no se ejecuta ninguna animación.
- Imágenes en WebP al tamaño al que se muestran, con `width`/`height` para que la página no salte al cargar.
- El menú móvil toma sus textos del idioma de la página (`<html lang>`).

## Automatización en GitHub

- `.github/workflows/check.yml`: ejecuta `scripts/check-site.mjs` en cada pull request y en cada push a `main`.
- `.github/dependabot.yml`: propone una vez al mes actualizar las acciones del flujo. La web no tiene dependencias de npm en producción.

## Autor

**Daniel Benito Díaz** · [GitHub](https://github.com/idanidev) · [LinkedIn](https://www.linkedin.com/in/iDanielBenito) · idanibenito2@gmail.com
