# Security

## How to report a vulnerability

**Do not open a public issue.** Use GitHub's private reporting: the repository's
[**Security → Report a vulnerability**](https://github.com/SergioVelmay/InteriorAI/security/advisories/new)
tab. Describe what you found, how to reproduce it and its possible impact. We aim to respond
within 7 days.

The full policy is in
[SECURITY.en.md](https://github.com/SergioVelmay/InteriorAI/blob/main/SECURITY.en.md).

## Scope

InteriorAI is designed to run **locally** (ports only on `127.0.0.1`) with your own Azure AI
Foundry credentials. The following are especially relevant:

- Exposure of secrets (`.env`, Azure keys) in the code, the logs or the history.
- Reading or writing outside `data/` (paths, file uploads).
- Calls to the AI (with a cost) without an explicit action by the user.

## Existing measures

- **Secrets** only in `.env` (never versioned) and masked in the configuration; gitleaks on
  every commit and over the whole history in the CI; GitHub secret scanning with push
  protection.
- **Uploads** validated by their content (signature and full decoding), with size and pixel
  limits.
- **Containers** without privileges (user 1000), with a read-only file system, no capabilities
  and with memory and CPU limits; the frontend has no credentials and mounts `data/` read-only.
- **Dependencies** monitored by Dependabot (Python, GitHub Actions and Docker images).
