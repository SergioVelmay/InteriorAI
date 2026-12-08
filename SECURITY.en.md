# Security policy

[Español](SECURITY.md) · **English**

## How to report a vulnerability

**Do not open a public issue.** Use GitHub's private reporting:
the **Security → Report a vulnerability** tab of this repository. Describe what you found, how to
reproduce it and its possible impact. I will try to reply within 7 days.

## Scope

InteriorAI is designed to run **locally** (ports published only on `127.0.0.1`) with your own
Azure AI Foundry credentials. The following are especially relevant:

- Exposure of secrets (`.env`, Azure keys) in the code, the logs or the history.
- Reading or writing outside `data/` (paths, file uploads).
- AI calls (with a cost) without an explicit user action.

## Existing measures

- Secrets only in `.env` (never versioned) and `SecretStr` in the configuration; gitleaks in
  pre-commit and over the whole history in the CI; GitHub secret scanning with push protection.
- Uploads validated by content (signature and full decoding), with size and pixel limits.
- Unprivileged containers (uid 1000); the frontend has no credentials and mounts `data/` as
  read-only.
- Dependabot for Python dependencies, GitHub Actions and Docker images.
