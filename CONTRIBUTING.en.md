# How to contribute to InteriorAI

[Español](CONTRIBUTING.md) · **English**

Thank you for your interest! Bug reports, ideas, documentation improvements and code are welcome.
Taking part in the project means accepting its [code of conduct](CODE_OF_CONDUCT.md) (in Spanish).

## Reporting a bug or suggesting an improvement

Open an [issue](https://github.com/SergioVelmay/InteriorAI/issues/new/choose) with the matching
template. Before that, check whether a similar one already exists.

- **Never paste your `.env`, keys or Azure endpoints**, neither in the text nor in screenshots.
- State the version and whether you use the simulation mode (`mock`) or the Azure mode (`azure`).
- **Vulnerabilities are not published in an issue**: follow the [security
  policy](SECURITY.en.md) (GitHub private report).

## Proposing changes

1. For large changes, open an issue first to discuss them.
2. Fork the repository and create a branch from `main` with a descriptive name
   (`fix/estimacion-bocetos`, `docs/manual-referencias`…).
3. Set up the environment and enable the checks before each commit:

    ```bash
    uv sync
    uvx pre-commit install
    ```

4. Make the change with its tests and, if the behavior changes, with its documentation.
5. Check that everything passes:

    ```bash
    uv run pytest
    uv run ruff check . && uv run ruff format --check .
    uv run --group docs python tools/web.py build   # if you touch the website (both languages)
    ```

6. Open a Pull Request to `main` with the template. The CI must end up green.

Everything works in **simulation mode**, without credentials or cost: you do not need an Azure
account to contribute, and the tests and the CI never call the real AI.

## Project rules

The full rules are in [`AGENTS.md`](AGENTS.md) (in Spanish); these are non-negotiable:

- **Zero secrets in the code.** Configuration is read from `.env` (never versioned); new variables
  are added to `.env.example`, without real values.
- **Zero commercial model names in the code.** AI is used by **role** (`PROMPT_ARCHITECT`,
  `REALISTIC_RENDERER`…) and always through `FoundryClient`, so that its cost is logged.
- **Everything works in `mock` mode.**
- **Human supervision:** no stage moves forward without the user's choice, and measurements are
  never made up.
- **`data/` belongs to the user:** it is never versioned; every write goes through the project
  repository.

## Conventions

| Topic | Convention |
|-------|------------|
| Code | Python 3.11 with type hints, Pydantic v2, asynchronous backend; `ruff` with 100-character lines |
| Language | Identifiers in English; UI text, documentation and commits in Spanish |
| Tests | Next to each package (`*/tests/`), without `__init__.py` and with unique file names |
| Commits | `tipo: descripción` (`feat`, `fix`, `docs`, `chore`, `test`, `refactor`) |
| API | If you change it, regenerate its schema: `cd backend && uv run python -m app.openapi` |

More detail in the [Development](https://sergiovelmay.github.io/InteriorAI/en/desarrollo/) section
of the documentation: environment, tests, CI and tools.

## License

By contributing, you agree that your contribution is published under the project's
[MIT license](LICENSE).
