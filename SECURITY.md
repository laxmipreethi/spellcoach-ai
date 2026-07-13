# Security policy

## Status

SpellCoach AI in this repository is a **local demo / prototype**. It is not a hardened production system. Do not deploy it as a real service for children or schools without a full security redesign.

## Demo credentials

Public demo parent login (intentionally documented for reviewers):

- Email: `parent@spellcoach.demo`
- Password: `spellcoach123`

These credentials are **for demonstration only**. Never reuse them in production. Children currently have **no** access code.

Configure locally via `prototype/.streamlit/secrets.toml` (gitignored). Use `secrets.toml.example` as the template.

## Secrets and keys

- Do not commit API keys, production passwords, JWTs, or `.env` files with secrets.
- `.env.example` documents optional variables; `OPENAI_API_KEY` is **not required** for the demo.
- Streamlit `secrets.toml` must remain untracked.

## Child data

- The prototype is designed around **demo word lists and synthetic progress**, not real child personal information.
- Do not upload PDFs or progress files containing real student names, dates of birth, school IDs, or other PII when filing issues or PRs.
- There is no production-grade consent, retention, or deletion workflow in this demo.

## What is in scope for reports

- Accidental secret exposure in the repository
- Unsafe defaults that would harm someone running the demo locally
- Documentation that misrepresents authentication or data handling

## What is out of scope

- “Missing enterprise SSO” or multi-tenant isolation in a prototype
- Denial-of-service against a reviewer’s laptop Streamlit process
- Issues that require inventing production features that do not exist

## Reporting a vulnerability

Please use **responsible disclosure**:

1. Prefer [GitHub Security Advisories](https://github.com/laxmipreethi/spellcoach-ai/security/advisories/new) (private) for this repository when available.
2. Or email: **security@spellcoach.demo** (placeholder — replace with a monitored maintainer address before public launch).

Include a clear description, steps to reproduce, and impact. Do not open a public issue with exploit details or real secrets.

We will acknowledge reports as capacity allows and coordinate a fix or documentation clarification for this prototype.
