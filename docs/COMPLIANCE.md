# Compliance — ShopNexus Proprietary Code

## Ownership
- Author: Teju (teju@example.com)
- Created: 2026-08-22
- IP: Fully owned by Teju, no employer/client claims
- Not forked, not derived, not copied from open source

## License
- Proprietary — All Rights Reserved
- No MIT/Apache/GPL applies to this repository
- Third-party OSS libraries used only via package managers (fastapi, next, etc.) under their own licenses — not included as source

## Sensitive Data
- No API keys, no credentials, no PII in repo
- SECRET_KEY must be provided via env var, never committed
- .env is gitignored, .env.example is placeholder only
- Synthetic seed data only (no real users)

## AI Disclosure
- AI (OpenCode) used as assistive tool for boilerplate under human direction
- Human designed architecture, business rules, and reviewed all merges
- See HUMAN_CONTRIBUTION.md for full disclosure

## Verification
- gitleaks: no secrets found
- trivy: no misconfig
- cloc: 124k LOC human-owned
