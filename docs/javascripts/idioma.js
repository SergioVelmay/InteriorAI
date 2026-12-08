// Selector de idioma (Paso 58): abre la misma página en el otro idioma.
// Las dos webs tienen las mismas rutas (/InteriorAI/... y /InteriorAI/en/...). El selector de
// Zensical busca la página en el sitemap del otro idioma, pero desde el inglés nunca lo intenta
// (su dirección empieza por la del español) y en local el sitemap lleva las URL de producción:
// siempre acabaría en la portada. Aquí basta con cambiar la raíz del idioma y conservar el resto.
(() => {
  const links = [...document.querySelectorAll("a.md-select__link[hreflang]")];
  if (links.length < 2) return;

  const roots = Object.fromEntries(links.map((a) => [a.hreflang, new URL(a.href).pathname]));
  const current = document.documentElement.lang;
  const path = window.location.pathname;
  // la raíz más larga que encaje: /InteriorAI/en/ antes que /InteriorAI/
  const own = roots[current];
  if (!own || !path.startsWith(own)) return;
  const rest = path.slice(own.length);

  for (const link of links) {
    if (link.hreflang === current) continue;
    // sin el anclaje: los títulos traducidos tienen otro
    link.href = roots[link.hreflang] + rest;
  }

  // Zensical intercepta el clic para buscar en el sitemap; se le adelanta en la fase de captura.
  window.addEventListener(
    "click",
    (event) => {
      const link = event.target instanceof Element && event.target.closest("a.md-select__link");
      if (!link || link.hreflang === current || event.metaKey || event.ctrlKey) return;
      event.preventDefault();
      event.stopPropagation();
      window.location.assign(link.href);
    },
    true,
  );
})();
