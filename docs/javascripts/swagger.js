// Swagger de «API REST» (Paso 57): el iframe de referencia/swagger.html crece con su contenido
// (sin barra de desplazamiento propia) y sigue el tema claro/oscuro de la web.
(() => {
  const frame = document.getElementById("iai-swagger");
  if (!frame) return;

  const isDark = () => document.body.getAttribute("data-md-color-scheme") === "slate";

  const attach = () => {
    const doc = frame.contentDocument;
    if (!doc || !doc.body) return;
    const syncTheme = () => doc.documentElement.classList.toggle("dark-mode", isDark());
    const fitHeight = () => {
      frame.style.height = `${doc.documentElement.scrollHeight}px`;
    };
    syncTheme();
    new MutationObserver(syncTheme).observe(document.body, {
      attributes: true,
      attributeFilter: ["data-md-color-scheme"],
    });
    new ResizeObserver(fitHeight).observe(doc.body);
    fitHeight();
  };

  frame.addEventListener("load", attach);
  // por si el iframe terminó de cargar antes que este script (antes es about:blank)
  const loaded = frame.contentWindow?.location.href.endsWith("swagger.html");
  if (loaded && frame.contentDocument.readyState === "complete") attach();
})();
