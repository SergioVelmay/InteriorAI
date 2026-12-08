# Releases

InteriorAI follows [semantic versioning](https://semver.org/): `MAJOR.MINOR.PATCH`.
A **major** release brings incompatible changes (to the configuration, the data or the API) and
explains how to upgrade; data is migrated automatically at startup.

The details of each release are in the
[CHANGELOG](https://github.com/SergioVelmay/InteriorAI/blob/main/CHANGELOG.md) and in the
[GitHub Releases](https://github.com/SergioVelmay/InteriorAI/releases).

| Release | Date | Highlights |
|---------|------|------------|
| [4.3.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.3.0) | 2026-12-08 | This documentation also in English, built with Zensical, and dependencies up to date with no security alerts |
| [4.2.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.2.0) | 2026-11-08 | Overlay the SketchUp 3D schematic on any image and measure its fidelity, compose starting from the schematic itself, and your instructions saved with each image |
| [4.1.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.1.0) | 2026-11-02 | Discard and restore candidates, preview when uploading a reference, buttons and controls locked while processing |
| [4.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v4.0.0) | 2026-10-29 | More precise prompts, no compatibility with v1 (data schema v3), this documentation and prices checked against the actual bill |
| [3.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v3.0.0) | 2026-10-27 | Full polish of the interface after a real case, and roles with new names |
| [2.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v2.0.0) | 2026-10-25 | Workflow redesign: analyzed references (recipe and reference sheet), automatic prompts and three studio tabs |
| [1.0.0](https://github.com/SergioVelmay/InteriorAI/releases/tag/v1.0.0) | 2026-10-18 | First release: design brief, sketches, composition and final render |

## How to upgrade

```bash
git pull
docker compose up --build -d
```

### From 4.2.0 to 4.3.0

No changes to the `.env` and no data migration. If you work outside Docker, the project now
requires Python 3.11.5 or later within 3.11 (`uv sync` checks it).

### From 4.1.0 to 4.2.0

No changes to the `.env` and no data migration. The instructions you write when generating are
saved with each image in a new field (`indications`) that 4.1.0 ignores.

### From 4.0.0 to 4.1.0

No changes to the `.env` and no data migration. Discarded images use a new status
(`descartado`) that 4.0.0 does not read: do not go back to 4.0.0 with data that has discarded
images.

### From 3.x to 4.0.0

Data moves to schema v3 automatically at startup; each project keeps a copy in
`metadatos.v2.json`. Images from v1 remain in their galleries as standalone images, without their
brief. The `/briefs` API endpoints are removed. The `PROMPT_ARCHITECT_TIMEOUT_S` variable is
new and optional (300 s by default).

### From 2.x to 3.0.0

The roles are renamed, including in the `.env` variables (`DEPLOYMENT_ROLE_*`,
`*_REASONING_EFFORT` and `GEOMETRY_AUDITOR_TIMEOUT_S`). Rename them; if any remains with the old
name, the application warns you at startup and does not use it.

| Before (up to 2.0.0) | Since 3.0.0 |
|----------------------|-------------|
| `PROMPT_ENGINEER` | `PROMPT_ARCHITECT` |
| `FAST_DRAFT` | `FAST_DRAFT_MAKER` |
| `STRUCTURAL_COMPOSER` | `COMPOSITION_BUILDER` |
| `PHOTOREALISTIC_RENDERER` | `REALISTIC_RENDERER` |
| `GEOMETRIC_AUDITOR` | `GEOMETRY_AUDITOR` |
| `REFERENCE_ANALYST` | (unchanged) |

### From 1.0.0

4.0.0 no longer reads data from 1.0.0: first upgrade with 3.0.0 (`git checkout v3.0.0`, start it
so that it migrates the data) and then to the latest release.
