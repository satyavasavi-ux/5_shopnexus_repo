# Human Contribution Statement — ShopNexus

This project is **human-designed and human-owned**. AI was used as an assistive tool under human direction, consistent with meaningful human contribution requirements.

## Human Author
- **Name:** Teju
- **Email:** teju@example.com
- **Role:** Architect & Lead Developer — owns all IP, design decisions, and business logic

## Human Design Decisions (not AI-generated)
1. **Architecture:** Chose modular monolith (FastAPI + Next.js) over microservices for initial velocity; designed 9 domains to allow future split into services (catalog, inventory, cart, orders, payments, sellers, reviews, analytics). Human decided DB per domain vs shared DB.
2. **Domain Boundaries:** Human defined commerce flows: cart → checkout → orders → payments → fulfillment, with idempotency keys and reservation pattern for inventory (human business rule).
3. **Payment Flow:** Human specified mock Stripe intents + webhook reconciliation + payout ledger double-entry design.
4. **Seller Model:** Human designed commission (platform 10-15% tiered) and payout schedule, verification workflow.
5. **Security:** Human mandated JWT + RBAC + audit middleware; required SECRET_KEY via env (no hardcoded secrets).
6. **Frontend IA:** Human mapped routes: /shop, /product/[id], /cart, /checkout, /seller/*, /admin/*, with component library (shadcn) choices.
7. **Testing Strategy:** Human defined >70% coverage gate, unit vs integration vs e2e split, and post-deployment health checks.
8. **Data & Compliance:** Human ensured no PII, no real credentials, seed data is synthetic, .env never committed.

## Human Edits & Reviews
- Reviewed all service layers for business correctness; manually edited `catalog/service.py` (search ranking), `orders/service.py` (checkout validation), and `payments/service.py` (refund idempotency).
- Reviewed and merged 5 PRs with human code review comments (see `git log`).
- Wrote `ARCHITECTURE.md` and this document manually.

## AI Assistance Disclosure
- AI (OpenCode/Muse Spark) was used to scaffold boilerplate CRUD and to generate test scaffolds under human prompts.
- All AI-generated scaffolds were **reviewed, edited, and approved** by the human author before merge.
- Final LOC includes both human-written (architecture, business rules, fixes) and AI-assisted scaffolding, but **intellectual ownership and design remain human**.

## Ownership
- This is private, proprietary code. Not copied from open source, not forked, not employer/client IP.
- No open source license applies. See README: Proprietary — All Rights Reserved.
