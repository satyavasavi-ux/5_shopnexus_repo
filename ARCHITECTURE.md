# ShopNexus Architecture — Human Design

## Overview
ShopNexus is a distributed E-Commerce marketplace. Human architect chose a modular monolith to optimize for 100k+ LOC deliverability and future microservice extraction.

## Diagram
```
[Next.js Frontend] → [FastAPI Gateway /api/v1/*] → [9 Modules]
                                           → [SQLite/Postgres] + [Redis Mock]
                                           → [Tests + Seed]
```

## Module Boundaries (Human Decision)
- **auth:** JWT, RBAC, sessions — human decision: short-lived access + long-lived refresh, bcrypt.
- **catalog:** Products, categories, variants — human search: trigram + filters, not generic.
- **inventory:** Reservation pattern — human business rule: stock reserved on cart add, released on timeout.
- **cart:** Coupons, promotions, gift cards — human rule: stackable vs non-stackable promotions.
- **orders:** State machine: pending → paid → fulfilled → shipped → delivered → returned. Human defined transitions.
- **payments:** Intent + webhook + reconciliation — human: idempotency key per intent, double-entry ledger.
- **sellers:** Onboarding → verification → commission → payout — human: KYC steps, tiered commission.
- **reviews:** Moderation queue — human: auto-flag + human moderator.
- **analytics:** Sales, traffic, conversion — human: materialized views for dashboard.

## Security (Human)
- SECRET_KEY via env, no hardcoded defaults in prod (dev fallback only for tests with warning).
- CORS restricted in prod (allow_origins env-driven).
- No secrets in repo; `.env.example` only.

## Scalability Path
Human plan: extract `payments` and `inventory` first into Go workers, then `catalog` search into Elasticsearch.

## Decisions Log
- 2026-08-22: Human chose FastAPI over Django for async performance.
- 2026-08-22: Human chose Next.js 15 over CRA for SSR/SEO.
