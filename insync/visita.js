// Cuenta la visita (#87), sin cookies y sin guardar nada en el navegador: qué página, de dónde
// llega quien entra, su zona horaria, su idioma y si es un móvil. Ni IP ni ningún identificador.
// Lo recibe la función `visita-web` de Supabase y lo ve el panel de métricas de la app.
(function () {
  try {
    if (navigator.doNotTrack === "1" || navigator.webdriver) return;
    if (/bot|crawl|spider|slurp|preview|lighthouse|headless/i.test(navigator.userAgent)) return;
    var aqui = new URL(location.href);
    var antes = document.referrer ? new URL(document.referrer) : null;
    // Entra a la web quien llega de fuera (o sin página anterior); lo demás es moverse por dentro.
    var entra = !antes || antes.host !== location.host;
    var datos = JSON.stringify({
      p: aqui.pathname,
      o: entra ? (aqui.searchParams.get("utm_source") || (antes ? antes.host : "")) : "",
      e: entra,
      z: (Intl.DateTimeFormat().resolvedOptions().timeZone || ""),
      l: (navigator.language || ""),
      m: /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent)
    });
    // text/plain para que el navegador no pida permiso antes (CORS): no se lee la respuesta.
    navigator.sendBeacon("https://hkigibrzkeesnslugdij.supabase.co/functions/v1/visita-web",
      new Blob([datos], { type: "text/plain" }));
  } catch (e) { /* contar nunca puede romper la página */ }
})();
