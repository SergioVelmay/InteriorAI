# Project

InteriorAI is free software under the [MIT license](licencia.md), developed in the open on
[GitHub](https://github.com/SergioVelmay/InteriorAI).

## How it is developed

- **In steps.** Each change is a step with its own branch (`feat/paso-NN`), its Pull Request and
  its document in the
  [step log](https://github.com/SergioVelmay/InteriorAI/tree/main/docs/pasos): goal,
  decisions, implementation, validation and pending items. Anything deferred goes to the
  [backlog](https://github.com/SergioVelmay/InteriorAI/blob/main/docs/pasos/BACKLOG.md).
- **Continuous integration.** On every Pull Request, GitHub Actions runs lint, tests, gitleaks
  over the whole history, the Docker image build, the Postman collection and the Playwright
  tests, always in simulation mode and without secrets. `main` only accepts changes with the CI
  green.
- **Releases** follow [SemVer](https://semver.org/): each major release brings
  incompatible changes, with its upgrade notes. See [Releases](versiones.md).
- **This documentation** is published automatically on GitHub Pages when changes are merged into
  `main`; its sources are in the repository's
  [`docs/`](https://github.com/SergioVelmay/InteriorAI/tree/main/docs) folder (every page has a
  button to edit it).

## Links

| | |
|---|---|
| Code | <https://github.com/SergioVelmay/InteriorAI> |
| Published releases | [Releases](https://github.com/SergioVelmay/InteriorAI/releases) |
| Change history | [CHANGELOG.md](https://github.com/SergioVelmay/InteriorAI/blob/main/CHANGELOG.md) |
| Report a bug or suggest an improvement | [Issues](https://github.com/SergioVelmay/InteriorAI/issues) |
| Report a vulnerability | [Security](seguridad.md) (privately) |
| Contribute | [Guide and code of conduct](contribuir.md) |
