# Versiones

InteriorAI sigue el [versionado semántico](https://semver.org/lang/es/): `MAYOR.MENOR.PARCHE`.
Una versión **mayor** trae cambios incompatibles (de configuración, de datos o de la API) y
explica cómo actualizar; los datos se migran solos al arrancar.

El detalle de cada versión está en el
[CHANGELOG](https://github.com/SergioVelmay/InteriorAI/blob/main/CHANGELOG.md) y en las
[Releases de GitHub](https://github.com/SergioVelmay/InteriorAI/releases).

| Versión | Fecha | Lo principal |
|---------|-------|--------------|
| [4.3.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.3.0) | 2026-12-08 | Esta documentación también en inglés, construida con Zensical, y las dependencias al día sin alertas de seguridad |
| [4.2.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.2.0) | 2026-11-08 | Superponer el esquema 3D de SketchUp sobre cualquier imagen y medir su fidelidad, componer partiendo del propio esquema y tus indicaciones guardadas con cada imagen |
| [4.1.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.1.0) | 2026-11-02 | Descartar y recuperar candidatas, vista previa al subir una referencia, botones y controles bloqueados mientras se procesa |
| [4.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.0.0) | 2026-10-29 | Prompts más precisos, sin la compatibilidad con la v1 (esquema de datos v3), esta documentación y precios contrastados con la factura real |
| [3.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v3.0.0) | 2026-10-27 | Pulido completo de la interfaz tras un caso real y roles con nombres nuevos |
| [2.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v2.0.0) | 2026-10-25 | Rediseño del flujo: referencias analizadas (receta y ficha), prompts automáticos y tres pestañas de estudio |
| [1.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v1.0.0) | 2026-10-18 | Primera versión: brief de diseño, bocetos, composición y render final |

## Cómo actualizar

```bash
git pull
docker compose up --build -d
```

### Desde la 4.2.0 a la 4.3.0

Sin cambios en el `.env` ni migración de datos. Si trabajas fuera de Docker, el proyecto exige
ahora Python 3.11.5 o superior dentro de la 3.11 (`uv sync` lo comprueba).

### Desde la 4.1.0 a la 4.2.0

Sin cambios en el `.env` ni migración de datos. Las indicaciones que escribes al generar quedan
guardadas con cada imagen en un campo nuevo (`indications`) que la 4.1.0 ignora.

### Desde la 4.0.0 a la 4.1.0

Sin cambios en el `.env` ni migración de datos. Las imágenes descartadas usan un estado nuevo
(`descartado`) que la 4.0.0 no lee: no vuelvas a la 4.0.0 con datos que tengan descartes.

### Desde la 3.x a la 4.0.0

Los datos pasan solos al esquema v3 al arrancar; cada proyecto guarda una copia en
`metadatos.v2.json`. Las imágenes de la v1 siguen en sus galerías como imágenes sueltas, sin su
brief. Desaparecen los endpoints `/briefs` de la API. La variable `PROMPT_ARCHITECT_TIMEOUT_S` es
nueva y opcional (300 s por defecto).

### Desde la 2.x a la 3.0.0

Los roles cambian de nombre, también en las variables del `.env` (`DEPLOYMENT_ROLE_*`,
`*_REASONING_EFFORT` y `GEOMETRY_AUDITOR_TIMEOUT_S`). Renómbralas; si queda alguna con el nombre
anterior, la aplicación avisa al arrancar y no la usa.

| Antes (hasta la 2.0.0) | Desde la 3.0.0 |
|------------------------|----------------|
| `PROMPT_ENGINEER` | `PROMPT_ARCHITECT` |
| `FAST_DRAFT` | `FAST_DRAFT_MAKER` |
| `STRUCTURAL_COMPOSER` | `COMPOSITION_BUILDER` |
| `PHOTOREALISTIC_RENDERER` | `REALISTIC_RENDERER` |
| `GEOMETRIC_AUDITOR` | `GEOMETRY_AUDITOR` |
| `REFERENCE_ANALYST` | (sin cambios) |

### Desde la 1.0.0

La 4.0.0 ya no lee los datos de la 1.0.0: actualiza antes con la 3.0.0 (`git checkout v3.0.0`,
arranca para que migre los datos) y después a la última.
