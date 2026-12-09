#!/usr/bin/env python3
"""Genera la portada en inglés (en/index.html) a partir de la española (index.html).

Uso: python3 scripts/build-en.py
Cada traducción tiene que encontrar su texto en la portada española: si cambias un texto allí,
el script falla y te dice cuál, para que actualices también la traducción. Al final comprueba
que no queden restos de español en el texto visible.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
s = (ROOT / 'index.html').read_text(encoding='utf-8')

T = [
# --- <head> ---
('<html lang="es">', '<html lang="en">'),
('content="Daniel Benito Díaz, desarrollador full-stack (React, Angular, Spring Boot) con 5 años de experiencia y apps iOS propias en el App Store: All1Fit, InSync, Clarity e iTurn."',
 'content="Daniel Benito Díaz, full-stack developer (React, Angular, Spring Boot) with 5 years of experience and his own iOS apps on the App Store: All1Fit, InSync, Clarity and iTurn."'),
('<link rel="canonical" href="https://dvni.dev/">', '<link rel="canonical" href="https://dvni.dev/en/">'),
('content="Full-stack con React, Angular y Spring Boot, y apps iOS nativas en el App Store: All1Fit, InSync, Clarity e iTurn."',
 'content="Full-stack with React, Angular and Spring Boot, plus native iOS apps on the App Store: All1Fit, InSync, Clarity and iTurn."'),
('<meta property="og:url" content="https://dvni.dev/">', '<meta property="og:url" content="https://dvni.dev/en/">'),
('https://dvni.dev/images/og-cover.jpg', 'https://dvni.dev/images/og-cover-en.jpg'),
('<meta property="og:locale" content="es_ES">\n    <meta property="og:locale:alternate" content="en_GB">',
 '<meta property="og:locale" content="en_GB">\n    <meta property="og:locale:alternate" content="es_ES">'),
('content="Full-stack con React, Angular y Spring Boot, y apps iOS nativas en el App Store."',
 'content="Full-stack with React, Angular and Spring Boot, plus native iOS apps on the App Store."'),
('<!-- Fuentes propias: sin peticiones a Google Fonts -->', '<!-- Self-hosted fonts: no requests to Google Fonts -->'),
('<!-- Datos estructurados -->', '<!-- Structured data -->'),
('"@id": "https://dvni.dev/#perfil",\n                "url": "https://dvni.dev/",', '"@id": "https://dvni.dev/en/#profile",\n                "url": "https://dvni.dev/en/",'),
('"mainEntity": { "@id": "https://dvni.dev/#daniel" },\n                "inLanguage": "es"', '"mainEntity": { "@id": "https://dvni.dev/#daniel" },\n                "inLanguage": "en"'),
('"description": "Calendario de turnos para iPhone, solo o en pareja: cada uno mete su cuadrante y los dos ven quién trabaja, quién libra y qué días libran juntos."',
 '"description": "Shift calendar for iPhone, alone or as a couple: each person enters their rota once and both see who works, who is off and which days you are both free."'),
('"operatingSystem": "iOS 17 o posterior"', '"operatingSystem": "iOS 17 or later"'),
('<!-- Estilos -->', '<!-- Styles -->'),
('<!-- Scripts (defer: no bloquean el pintado) -->', '<!-- Scripts (defer: they do not block rendering) -->'),

# --- Navegación ---
('<a class="skip-link" href="#contenido">Saltar al contenido</a>', '<a class="skip-link" href="#contenido">Skip to content</a>'),
('<nav aria-label="Principal">', '<nav aria-label="Main">'),
('<a class="logo" href="/" aria-label="dvni.dev, inicio">', '<a class="logo" href="/en/" aria-label="dvni.dev, home">'),
('<li><a href="#about">Sobre mí</a></li>', '<li><a href="#about">About</a></li>'),
('<li><a href="#projects">Proyectos</a></li>', '<li><a href="#projects">Projects</a></li>'),
('<li><a href="#experience">Experiencia</a></li>', '<li><a href="#experience">Experience</a></li>'),
('<li><a href="#certifications">Certificaciones</a></li>', '<li><a href="#certifications">Education</a></li>'),
('<li><a href="#contact">Contacto</a></li>', '<li><a href="#contact">Contact</a></li>'),
('<li><a href="/en/" hreflang="en" lang="en" class="nav-lang" aria-label="English version">EN</a></li>',
 '<li><a href="/" hreflang="es" lang="es" class="nav-lang" aria-label="Versión en español">ES</a></li>'),

# --- Hero ---
('alt="Logotipo de iDaniDev"', 'alt="iDaniDev logo"'),
('Disponible para nuevos proyectos', 'Open to new projects'),
('Hola, soy<br>', "Hi, I'm<br>"),
('''                    Desarrollador <strong>full-stack</strong> con 5 años de experiencia en <strong>React</strong>, <strong>Angular</strong>
                    y <strong>Spring Boot</strong>: migraciones a gran escala, librerías reutilizables y
                    microservicios. Desarrollo <strong>iOS nativo (Swift/SwiftUI)</strong> con apps publicadas en el
                    <strong>App Store</strong> y foco creciente en desarrollo asistido por <strong>IA</strong> y automatización.''',
 '''                    <strong>Full-stack</strong> developer with 5 years of experience in <strong>React</strong>, <strong>Angular</strong>
                    and <strong>Spring Boot</strong>: large-scale migrations, reusable libraries and
                    microservices. I build <strong>native iOS apps (Swift/SwiftUI)</strong> published on the
                    <strong>App Store</strong>, with a growing focus on <strong>AI</strong>-assisted development and automation.'''),
('<span>Ver Proyectos</span>', '<span>See projects</span>'),
('<span>Contactar</span>', '<span>Get in touch</span>'),
('<a href="/cv/" class="btn btn-secondary magnetic">', '<a href="/cv/en/" class="btn btn-secondary magnetic">'),
('<div class="stat-label">Años experiencia</div>', '<div class="stat-label">Years of experience</div>'),
('<div class="stat-label">Proyectos</div>', '<div class="stat-label">Projects</div>'),
('<div class="stat-label">Empresas</div>', '<div class="stat-label">Companies</div>'),
('<div class="stat-label">Apps en App Store</div>', '<div class="stat-label">Apps on the App Store</div>'),

# --- Skills ---
('<div class="section-tag">// Mis habilidades</div>', '<div class="section-tag">// What I do</div>'),
('<h2 class="section-title">Stack Tecnológico</h2>', '<h2 class="section-title">Tech Stack</h2>'),
('<p>Apps nativas para el ecosistema Apple con publicación en App Store y Apple Watch.</p>', '<p>Native apps for the Apple ecosystem, shipped to the App Store and Apple Watch.</p>'),
('<p>Interfaces modernas, responsivas y con animaciones fluidas que mejoran la experiencia de usuario.</p>', '<p>Modern, responsive interfaces with smooth animations that improve the user experience.</p>'),
('<p>APIs robustas y microservicios escalables con las mejores prácticas de la industria.</p>', '<p>Robust APIs and scalable microservices built on industry best practices.</p>'),
('<h3>Bases de Datos</h3>', '<h3>Databases</h3>'),
('<p>Diseño y optimización de esquemas para aplicaciones de alto rendimiento.</p>', '<p>Schema design and tuning for high-performance applications.</p>'),
('<h3>Otros</h3>', '<h3>Other</h3>'),
('<p>Plataformas y herramientas complementarias del stack profesional.</p>', '<p>Platforms and tools that round out the stack.</p>'),
('<h3>IA & Automatización</h3>', '<h3>AI &amp; Automation</h3>'),
('<p>Desarrollo asistido por IA, prompt engineering y automatización de procesos con Python.</p>', '<p>AI-assisted development, prompt engineering and process automation with Python.</p>'),
('<span class="skill-tag">APIs REST</span>', '<span class="skill-tag">REST APIs</span>'),
('<span class="skill-tag">Microservicios</span>', '<span class="skill-tag">Microservices</span>'),
('<span class="skill-tag">APIs LLM (Claude/OpenAI)</span>', '<span class="skill-tag">LLM APIs (Claude/OpenAI)</span>'),
('<span class="skill-tag">Automatización Python</span>', '<span class="skill-tag">Python automation</span>'),

# --- InSync ---
('<!-- InSync: app destacada -->', '<!-- InSync: featured app -->'),
('<div class="section-tag">// App destacada</div>', '<div class="section-tag">// Featured app</div>'),
('<div class="is-name">InSync: Turnos en Pareja</div>', '<div class="is-name">InSync</div>'),
('<div class="is-sub">Calendario de turnos para iPhone</div>', '<div class="is-sub">Shift calendar for iPhone</div>'),
('<p class="is-claim">Tus turnos, claros de un vistazo. Solo o en pareja.</p>', '<p class="is-claim">Your shifts, clear at a glance. On your own or as a couple.</p>'),
('''<p class="is-lead">Metes tu cuadrante una vez (rotativos, noches, guardias) y el mes se rellena solo. Lo
                    ves en el calendario y en el widget, sin anuncios. Y si tu pareja también trabaja a turnos, los dos
                    veis quién trabaja, quién libra y <strong>qué días libráis juntos</strong>. Se acabó la foto del
                    cuadrante por WhatsApp.</p>''',
 '''<p class="is-lead">Enter your rota once (rotating shifts, nights, on-call) and the month fills itself in. You
                    see it in the calendar and on the widget, with no ads. And if your partner works shifts too, you both
                    see who works, who is off and <strong>which days you are both free</strong>. No more sending photos
                    of the rota on WhatsApp.</p>'''),
('<ul class="is-badges" aria-label="Datos rápidos">', '<ul class="is-badges" aria-label="Key facts">'),
(' Gratis y sin anuncios</li>', ' Free, no ads</li>'),
(' Español e inglés</li>', ' English and Spanish</li>'),
(' Versión 1.0.14</li>', ' Version 1.0.14</li>'),
('<span>Descargar en la App Store</span>', '<span>Download on the App Store</span>'),
('<a href="/insync/" class="btn btn-secondary">\n                        <span>Web de InSync</span>', '<a href="/insync/en/" class="btn btn-secondary">\n                        <span>InSync website</span>'),
('aria-label="Capturas de InSync"', 'aria-label="InSync screenshots"'),
('src="/insync/img/widget-es.webp"', 'src="/insync/img/widget-en.webp"'),
('alt="Widget de InSync en la pantalla de inicio con el turno de hoy de los dos"', "alt=\"InSync widget on the Home Screen showing today's shift for both of you\""),
('<figcaption>Sin abrir la app</figcaption>', '<figcaption>Without opening the app</figcaption>'),
('src="/insync/img/mes-es.webp"', 'src="/insync/img/mes-en.webp"'),
('alt="Mes de turnos de una pareja en InSync, con los días que libran juntos marcados"', 'alt="A month of shifts for a couple in InSync, with the days they are both off highlighted"'),
('<figcaption>El mes de los dos</figcaption>', '<figcaption>Your month, together</figcaption>'),
('src="/insync/img/compra-es.webp"', 'src="/insync/img/compra-en.webp"'),
('alt="Lista de la compra compartida en InSync"', 'alt="Shared shopping list in InSync"'),
('<figcaption>Y lo de casa</figcaption>', '<figcaption>And the household</figcaption>'),
('<h3 class="is-h3 reveal">Qué hace</h3>', '<h3 class="is-h3 reveal">What it does</h3>'),
('<h4>Turnos rotativos en dos minutos</h4>', '<h4>Rotating shifts in two minutes</h4>'),
('''<p>Plantillas 5x2, 4x2, 2-2-3 o mañana, tarde y noche, o tu propio ciclo por semanas. El mes se rellena
                    solo y un cambio suelto es un toque. También horario fijo de lunes a viernes.</p>''',
 '''<p>5x2, 4x2, 2-2-3 or morning/afternoon/night templates, or your own weekly cycle. The month fills itself
                    in and a one-off swap is a single tap. Fixed Monday-to-Friday hours work too.</p>'''),
('<h4>«Libráis juntos»</h4>', '<h4>“Off together”</h4>'),
('''<p>Los próximos días que libráis los dos, marcados con un corazón en el mes. Lo que cambia uno le llega al
                    otro en segundos.</p>''',
 '''<p>Your next days off together, marked with a heart on the month. What one of you changes reaches the
                    other in seconds.</p>'''),
('<h4>Horas y días libres</h4>', '<h4>Hours and days off</h4>'),
('''<p>Horas trabajadas por mes, con la comparación del año, y bolsas de vacaciones, asuntos propios o
                    convenio con lo que queda de cada una.</p>''',
 '''<p>Hours worked per month, compared across the year, plus balances for holidays, personal days or
                    contract leave showing what is left of each.</p>'''),
('<h4>Calendario compartido</h4>', '<h4>Shared calendar</h4>'),
('''<p>Vistas de mes, quincena, semana y día, búsqueda de eventos y los calendarios del iPhone (iCloud, Google
                    u Outlook) dentro, eligiendo qué se comparte.</p>''',
 '''<p>Month, fortnight, week and day views, event search and your iPhone calendars (iCloud, Google
                    or Outlook) inside, choosing what gets shared.</p>'''),
('<h4>La casa, también</h4>', '<h4>The home, too</h4>'),
('''<p>Compra por supermercado, tareas con responsable, notas con checklist y viajes por días con sus
                    adjuntos. Igual en los dos móviles.</p>''',
 '''<p>Shopping by supermarket, chores with an owner, checklist notes and day-by-day trips with their
                    attachments. The same on both phones.</p>'''),
('<h4>Widgets, Siri y sin cobertura</h4>', '<h4>Widgets, Siri and offline</h4>'),
('''<p>Widgets de hoy, semana, mes, cuatro semanas y compra; atajos de Siri («¿qué tengo hoy?») y funciona sin
                    red: se guarda en el móvil y se sincroniza al volver.</p>''',
 '''<p>Today, week, month, four-week and shopping widgets; Siri shortcuts (“what am I working today?”) and it works
                    offline: it saves on the phone and syncs when you are back online.</p>'''),
('<h3 class="is-h3">Para quién trabaja a turnos</h3>', '<h3 class="is-h3">For people who work shifts</h3>'),
('''<li>Enfermería</li><li>TCAE</li><li>Medicina y guardias</li><li>Policía</li><li>Guardia Civil</li>
                <li>Bomberos</li><li>Fábricas con turnos rotativos</li><li>Seguridad</li><li>Hostelería</li>''',
 '''<li>Nurses</li><li>Healthcare assistants</li><li>Doctors on call</li><li>Police</li><li>Civil Guard</li>
                <li>Firefighters</li><li>Factory rotating shifts</li><li>Security</li><li>Hospitality</li>'''),
('''<p>Y para sus parejas, que no tienen por qué ir a turnos. También vale para una sola persona: el calendario,
                las horas y el widget funcionan igual sin nadie más.</p>''',
 '''<p>And for their partners, who do not need to work shifts themselves. It also works for one person: the calendar,
                the hours and the widget work just the same on your own.</p>'''),
('<h3 class="is-h3">Precio</h3>', '<h3 class="is-h3">Pricing</h3>'),
('<div class="is-plan-name">Gratis</div>', '<div class="is-plan-name">Free</div>'),
('<li>Calendario compartido y tus turnos</li>', '<li>Shared calendar and your shifts</li>'),
('<li>Turnos de tu pareja y «Libráis juntos»</li>', '<li>Your partner’s shifts and “Off together”</li>'),
('<li>Horas trabajadas y días libres</li>', '<li>Hours worked and days off</li>'),
('<li>Compra y recados</li>', '<li>Shopping and errands</li>'),
('<li>Widgets de hoy y de la semana</li>', '<li>Today and week widgets</li>'),
('<div class="is-plan-price">2,99 €<small>/mes</small> · 24,99 €<small>/año</small></div>', '<div class="is-plan-price">€2.99<small>/month</small> · €24.99<small>/year</small></div>'),
('<li>Widgets del mes, cuatro semanas y compra</li>', '<li>Month, four-week and shopping widgets</li>'),
('<li>Diez estilos para pintar los turnos</li>', '<li>Ten styles for painting your shifts</li>'),
('<li>5 calendarios externos</li>', '<li>5 external calendars</li>'),
('<li>100 viajes, 500 notas y listas, 500 MB de adjuntos</li>', '<li>100 trips, 500 notes and lists, 500 MB of attachments</li>'),
('<li><strong>Lo paga uno y lo tiene todo el grupo</strong></li>', '<li><strong>One person pays, the whole group gets it</strong></li>'),
('<p class="is-plan-note">El anual empieza con un mes de prueba gratis.</p>', '<p class="is-plan-note">The yearly plan starts with a one-month free trial.</p>'),
('<h3 class="is-h3">Privacidad</h3>', '<h3 class="is-h3">Privacy</h3>'),
(' Sin anuncios y sin vender datos</li>', ' No ads and no selling data</li>'),
(' No pide la ubicación</li>', ' Never asks for your location</li>'),
(' A las fotos adjuntas se les quitan las coordenadas antes de subirlas</li>', ' Location data is stripped from attached photos before upload</li>'),
(' Solo cuenta, de forma anónima y agregada, qué partes se usan</li>', ' Only counts which parts are used, anonymously and in aggregate</li>'),
(' Datos en servidores de Supabase en Irlanda (UE)</li>', ' Data on Supabase servers in Ireland (EU)</li>'),
(' La cuenta se borra desde la propia app</li>', ' You can delete your account from inside the app</li>'),
('<a href="/insync/privacidad.html" class="is-link">Política de privacidad completa ', '<a href="/insync/en/privacy.html" class="is-link">Full privacy policy '),
('<h3 class="is-h3">Cómo está hecha</h3>', '<h3 class="is-h3">How it is built</h3>'),
('<li>App nativa en SwiftUI con backend en Supabase: cuentas, base de datos y archivos.</li>', '<li>Native SwiftUI app with a Supabase backend: accounts, database and file storage.</li>'),
('''<li>Primero en local: todo se guarda en el móvil y se sincroniza al volver la red, sin perder
                        ediciones hechas sin cobertura.</li>''',
 '''<li>Local-first: everything saves on the phone and syncs when the network returns, without losing
                        edits made offline.</li>'''),
('''<li>Grupos con código de invitación que alguien de dentro tiene que aceptar; al salir, tus turnos y
                        lo personal se van contigo.</li>''',
 '''<li>Groups with invite codes that a current member must approve; when you leave, your shifts and
                        personal items go with you.</li>'''),
('<li>Widgets que se ponen al día sin abrir la app, incluidos los de página entera de iOS 27.</li>', '<li>Widgets that refresh without opening the app, including iOS 27 full-page widgets.</li>'),
('<li>Suscripción Pro compartida por todo el grupo, traducida al inglés y con Siri en los dos idiomas.</li>', '<li>A Pro subscription shared by the whole group, localised into English, with Siri in both languages.</li>'),
('''<li>Web bilingüe con guías por oficio, comparativas, sitemap con hreflang y <code>llms.txt</code> para
                        buscadores e IAs.</li>''',
 '''<li>Bilingual website with guides per profession, comparisons, a hreflang sitemap and <code>llms.txt</code> for
                        search engines and AIs.</li>'''),
('<h3 class="is-h3">Novedades</h3>', '<h3 class="is-h3">What’s new</h3>'),
('<li><span>1.0.14 · nov 2026</span>Política de privacidad al día y soporte en inglés.</li>', '<li><span>1.0.14 · Nov 2026</span>Updated privacy policy and support in English.</li>'),
('''<li><span>1.0.10 · oct 2026</span>«Libráis juntos», horario fijo, búsqueda de eventos y widgets de hoy
                        y semana gratis.</li>''',
 '''<li><span>1.0.10 · Oct 2026</span>“Off together”, fixed hours, event search and free today
                        and week widgets.</li>'''),
('''<li><span>1.0.9 · sep 2026</span>Turnos del grupo gratis, widget con el turno de los dos y Siri en
                        inglés.</li>''',
 '''<li><span>1.0.9 · Sep 2026</span>Group shifts for free, a widget with both shifts and Siri in
                        English.</li>'''),
('<li><span>1.0.7 · sep 2026</span>Calendario renovado, semana como agenda y vista Día.</li>', '<li><span>1.0.7 · Sep 2026</span>Redesigned calendar, week as an agenda and a Day view.</li>'),
('<li><span>1.0.5 · sep 2026</span>Bolsas de días libres, horas por mes y plantillas de rotación.</li>', '<li><span>1.0.5 · Sep 2026</span>Days-off balances, hours per month and rotation templates.</li>'),
('<li><span>1.0.2 · ago 2026</span>Versión en inglés, tema claro y oscuro y widgets nuevos.</li>', '<li><span>1.0.2 · Aug 2026</span>English version, light and dark themes and new widgets.</li>'),
('<a href="/insync/novedades.html" class="is-link">Todas las versiones ', '<a href="/insync/novedades.html" class="is-link" hreflang="es">All versions (in Spanish) '),
('<!-- div con role y no <nav>: el selector global "nav" le pondría la posición fija de la barra -->', '<!-- a div with a role, not <nav>: the global "nav" selector would make it fixed like the top bar -->'),
('aria-label="Guías de InSync"', 'aria-label="InSync guides"'),
(' Guías</h3>', ' Guides (in Spanish)</h3>'),
('<li><a href="/insync/turnos-en-pareja.html">Cómo compartir los turnos con tu pareja</a></li>', '<li><a href="/insync/turnos-en-pareja.html" hreflang="es">How to share shifts with your partner</a></li>'),
('<li><a href="/insync/apps-turnos-pareja.html">Apps para compartir turnos en pareja: comparativa</a></li>', '<li><a href="/insync/apps-turnos-pareja.html" hreflang="es">Apps for sharing shifts as a couple: a comparison</a></li>'),
('<li><a href="/insync/insync-o-timetree.html">InSync o TimeTree para parejas a turnos</a></li>', '<li><a href="/insync/insync-o-timetree.html" hreflang="es">InSync or TimeTree for couples who work shifts</a></li>'),
('<li><a href="/insync/turnos-enfermeria.html">Calendario de turnos para enfermería y TCAE</a></li>', '<li><a href="/insync/turnos-enfermeria.html" hreflang="es">Shift calendar for nurses and healthcare assistants</a></li>'),
('<li><a href="/insync/turnos-policia-guardia-civil.html">Cuadrante de turnos de policía y Guardia Civil</a></li>', '<li><a href="/insync/turnos-policia-guardia-civil.html" hreflang="es">Shift rota for police and the Civil Guard</a></li>'),
('<a href="/insync/soporte.html">Soporte</a>\n                <a href="/insync/en/" hreflang="en" lang="en">English</a>',
 '<a href="/insync/en/support.html">Support</a>\n                <a href="/insync/" hreflang="es" lang="es">Español</a>'),
('<use href="#icon-github"/></svg> Código\n', '<use href="#icon-github"/></svg> Source code\n'),

# --- Proyectos ---
('<!-- Projects Section -->', '<!-- Projects Section -->'),
('<div class="section-tag">// Proyectos destacados</div>', '<div class="section-tag">// Selected projects</div>'),
('<h2 class="section-title">Mi Trabajo Reciente</h2>', '<h2 class="section-title">Recent Work</h2>'),
('alt="Pantalla de All1Fit en un iPhone"', 'alt="All1Fit screen on an iPhone"'),
('<div class="featured-label">PROYECTO DESTACADO</div>', '<div class="featured-label">FEATURED PROJECT</div>'),
('iOS App - Publicada en App Store', 'iOS app · On the App Store'),
('''<p>App de fitness completa publicada en el App Store. Tracking de RM para CrossFit, entrenamientos
                    híbridos, temporizador Tabata con Live Activities, integración con HealthKit y Apple Watch companion
                    app. La app definitiva para atletas.</p>''',
 '''<p>A complete fitness app on the App Store. One-rep-max tracking for CrossFit, hybrid workouts, a Tabata
                    timer with Live Activities, HealthKit integration and an Apple Watch companion app. Built for
                    athletes.</p>'''),
('Ver código', 'View code'),
('alt="Pantalla de Clarity en un iPhone"', 'alt="Clarity screen on an iPhone"'),
('''<p>App de control de gastos personales con gráficas detalladas, categorías inteligentes y
                        sincronización con Firebase. Diseño minimalista centrado en la claridad de los datos.</p>''',
 '''<p>Personal expense tracker with detailed charts, smart categories and Firebase sync.
                        A minimal design focused on making the numbers clear.</p>'''),
('alt="Pantalla de iTurn en un iPhone"', 'alt="iTurn screen on an iPhone"'),
('<p>App iOS para importar tu calendario laboral desde PDF y consultarlo en tu iPhone. Pago único, sin suscripciones. Detección automática de turnos y sincronización con el calendario nativo.</p>',
 '<p>iOS app that imports your work schedule from a PDF so you can check it on your iPhone. One-time purchase, no subscription. Automatic shift detection and sync with the built-in Calendar.</p>'),
('Ver web', 'Visit site'),
('Código de la web', 'Website code'),
('Código iOS', 'iOS code'),
('Código web', 'Web app code'),
('<p>&copy; 2026 Daniel Benito Díaz · dvni.dev</p>', '<p>&copy; 2026 Daniel Benito Díaz · dvni.dev</p>'),
('<span>Desliza</span>', '<span>Scroll</span>'),
('alt="Icono de RepoMind"', 'alt="RepoMind icon"'),
('<div class="project-badge badge-new">Nuevo</div>', '<div class="project-badge badge-new">New</div>'),
('<div class="project-type">iOS App Nativa</div>', '<div class="project-type">Native iOS app</div>'),
('''<p>App iOS que conecta con GitHub para obtener tus proyectos y te permite gestionar tareas por voz y
                        texto. Tu asistente de desarrollo con inteligencia artificial integrada.</p>''',
 '''<p>iOS app that connects to GitHub to pull in your projects and lets you manage tasks by voice and
                        text. A development assistant with built-in AI.</p>'''),
('alt="Icono de RentalMngr"', 'alt="RentalMngr icon"'),
('''<p>Sistema completo para gestionar propiedades de alquiler, habitaciones, inquilinos, contratos y finanzas.
                        App iOS nativa y webapp full-stack con panel de administración y pagos en tiempo real.</p>''',
 '''<p>A complete system for managing rental properties, rooms, tenants, contracts and finances.
                        Native iOS app plus a full-stack web app with an admin panel and real-time payments.</p>'''),
('Página de la app', 'App page (Spanish)'),
('alt="Portada de la web de Brahma Sant Pere Pescador"', 'alt="Home page of the Brahma Sant Pere Pescador website"'),
('<div class="project-type">Web App - Producción</div>', '<div class="project-type">Web app · In production</div>'),
('<p>Web profesional para criadero de gallinas Brahma ornamentales. Catálogo de variedades, galería, mapa interactivo con Leaflet y diseño responsive con animaciones fluidas.</p>',
 '<p>Professional website for a breeder of ornamental Brahma chickens. Breed catalogue, gallery, an interactive Leaflet map and a responsive design with smooth animations.</p>'),
('''<p>Bloqueo de apps que no te prohíbe el móvil: al abrir una app que te roba el tiempo, FOCVS la frena
                        con una respiración guiada y te enseña tus Recordatorios pendientes. Sin cuenta, sin servidor y
                        sin rastreo: todo se queda en el iPhone.</p>''',
 '''<p>An app blocker that does not ban your phone: when you open an app that eats your time, FOCVS pauses
                        it with a guided breath and shows your pending Reminders. No account, no server and no
                        tracking: everything stays on the iPhone.</p>'''),
('<a href="/focvs/" class="project-link">', '<a href="/focvs/en/" class="project-link">'),
('<!-- Automatización de facturación -->', '<!-- Invoice automation -->'),
('<div class="project-badge badge-new">Automatización</div>', '<div class="project-badge badge-new">Automation</div>'),
('<div class="project-type">Automatización - Python</div>', '<div class="project-type">Automation · Python</div>'),
('<h3>Facturación Automatizada</h3>', '<h3>Automated Invoicing</h3>'),
('''<p>Pipeline que lee facturas del correo vía IMAP, extrae los datos de los PDF, descarga las de
                        portales sin API con Playwright, las archiva en Dropbox y envía el resumen por Telegram.
                        Cero intervención manual.</p>''',
 '''<p>A pipeline that reads invoices from email over IMAP, extracts the data from the PDFs, downloads those
                        from portals without an API using Playwright, files them in Dropbox and sends a summary on Telegram.
                        Zero manual work.</p>'''),

# --- Experiencia ---
('<div class="section-tag">// Trayectoria profesional</div>', '<div class="section-tag">// Career</div>'),
('<h2 class="section-title">Experiencia Laboral</h2>', '<h2 class="section-title">Work Experience</h2>'),
('<div class="timeline-date">Julio 2026 - Presente</div>', '<div class="timeline-date">July 2026 - Present</div>'),
('<li>Desarrollo frontend con React</li>', '<li>Frontend development with React</li>'),
('<div class="timeline-date">Mayo 2023 - Junio 2026</div>', '<div class="timeline-date">May 2023 - June 2026</div>'),
('<li>Migración de Angular v9 a v16 con creación de librerías propias reutilizables</li>', '<li>Migration from Angular v9 to v16, building reusable in-house libraries</li>'),
('<li>Microservicios en Spring Boot para gestión de parcelas de puertos</li>', '<li>Spring Boot microservices for managing port plots</li>'),
('<li>Implementación de arquitectura modular y escalable</li>', '<li>A modular, scalable architecture</li>'),
('<div class="timeline-date">Junio 2022 - Abril 2023</div>', '<div class="timeline-date">June 2022 - April 2023</div>'),
('<li>Desarrollo con Angular, PrimeNG y Spring Boot</li>', '<li>Development with Angular, PrimeNG and Spring Boot</li>'),
('<li>Gestión de bases de datos con SQL sobre Oracle</li>', '<li>SQL databases on Oracle</li>'),
('<li>Implementación de interfaces responsive con TypeScript</li>', '<li>Responsive interfaces in TypeScript</li>'),
('<div class="timeline-date">Noviembre 2021 - Mayo 2022</div>', '<div class="timeline-date">November 2021 - May 2022</div>'),
('<li>Desarrollo en plataforma Salesforce</li>', '<li>Development on the Salesforce platform</li>'),
('<li>Implementación de soluciones con Vlocity y OmniStudio</li>', '<li>Solutions built with Vlocity and OmniStudio</li>'),
('<li>Configuración de flujos de trabajo automatizados</li>', '<li>Automated workflow configuration</li>'),
('<div class="timeline-date">Marzo 2021 - Septiembre 2021</div>', '<div class="timeline-date">March 2021 - September 2021</div>'),
('<li>Desarrollo de módulos en Odoo</li>', '<li>Odoo module development</li>'),
('<li>Automatización de procesos con Python</li>', '<li>Process automation with Python</li>'),
('<li>Integración de sistemas empresariales</li>', '<li>Enterprise systems integration</li>'),

# --- Formación ---
('<div class="section-tag">// Formación</div>', '<div class="section-tag">// Education</div>'),
('<h2 class="section-title">Formación y Certificaciones</h2>', '<h2 class="section-title">Education &amp; Certifications</h2>'),
('<div class="cert-date">26 enero 2026 · ID: 5h86ub6cbtf8</div>', '<div class="cert-date">26 January 2026 · ID: 5h86ub6cbtf8</div>'),
('''<p class="cert-desc">Curso oficial de Anthropic sobre uso avanzado de Claude Code: workflows
                        agénticos, hooks, MCP, sub-agents y automatización de tareas de ingeniería.</p>''',
 '''<p class="cert-desc">Anthropic’s official course on advanced Claude Code usage: agentic workflows,
                        hooks, MCP, sub-agents and automating engineering tasks.</p>'''),
('Verificar certificado', 'Verify certificate'),
('<h3 class="cert-name">Técnico Superior en DAM</h3>', '<h3 class="cert-name">Higher VET Diploma in Multiplatform App Development</h3>'),
('''<p class="cert-desc">Desarrollo de Aplicaciones Multiplataforma: programación, bases de datos,
                        interfaces y desarrollo móvil.</p>''',
 '''<p class="cert-desc">Programming, databases, user interfaces and mobile development (DAM, Spain).</p>'''),
('<div class="cert-issuer">FP Grado Medio</div>', '<div class="cert-issuer">Intermediate VET</div>'),
('<h3 class="cert-name">Sistemas Microinformáticos y Redes</h3>', '<h3 class="cert-name">Computer Systems and Networks</h3>'),
('<p class="cert-desc">Montaje y mantenimiento de sistemas, redes locales y servicios de red.</p>', '<p class="cert-desc">Building and maintaining systems, local networks and network services.</p>'),
('<p class="languages-note reveal">Idiomas: Español (nativo) · Inglés (B2)</p>', '<p class="languages-note reveal">Languages: Spanish (native) · English (B2)</p>'),

# --- Contacto ---
('<div class="section-tag">// Contacto</div>', '<div class="section-tag">// Contact</div>'),
('<h2 class="section-title">Hablemos</h2>', '<h2 class="section-title">Let’s talk</h2>'),
('alt="Foto de Daniel Benito"', 'alt="Photo of Daniel Benito"'),
('''                    Disponible para proyectos freelance, colaboraciones y oportunidades laborales.''',
 '''                    Available for freelance projects, collaborations and job opportunities.'''),
('<a href="/cv/daniel-benito-cv.pdf" class="card-contact-item" download>', '<a href="/cv/daniel-benito-cv-en.pdf" class="card-contact-item" download>'),
('<span>CV en PDF</span>', '<span>Résumé (PDF)</span>'),
('aria-label="Volver arriba"', 'aria-label="Back to top"'),
]

missing = []
for es, en in T:
    if es not in s:
        missing.append(es)
    else:
        s = s.replace(es, en)
if missing:
    sys.exit('No encuentro estos textos en index.html (¿han cambiado?):\n\n' + '\n---\n'.join(m[:160] for m in missing))

# Restos de español en el texto visible (fuera de etiquetas, scripts y estilos).
visible = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<!--[\s\S]*?-->', '', s)
visible = re.sub(r'<[^>]+>', '\n', visible)
spanish = re.compile(r'\b(?:de la|del|los|las|para|con|una|tus|sin|también|qué|año|años|más|desde|según|está|cómo)\b|[ñ¿¡]', re.I)
allowed = {'Daniel Benito Díaz', 'Brahma Sant Pere Pescador', 'iFP Grupo Planeta', 'Naviera Armas', 'Baleària', 'Español'}
leftovers = [l.strip() for l in visible.split('\n') if l.strip() and spanish.search(l) and l.strip() not in allowed]
if leftovers:
    sys.exit('Quedan textos en español en en/index.html:\n  ' + '\n  '.join(leftovers))

(ROOT / 'en').mkdir(exist_ok=True)
(ROOT / 'en' / 'index.html').write_text(s, encoding='utf-8')
print(f'en/index.html generado ({len(T)} traducciones)')
