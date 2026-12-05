# SaaS Roadmap and Readiness

## Product maturity stages
1. **Concept** — purpose, target users, scope, and risks documented.
2. **Prototype** — a demonstrable user flow exists.
3. **MVP** — core user journey works with validation and error handling.
4. **Private Beta** — access control, privacy, monitoring, and user feedback are in place.
5. **Production Candidate** — security review, tests, backup/restore, support, and release process pass.
6. **Live Verified** — production URL and critical user flows are checked with dated evidence.
7. **Operated SaaS** — usage, reliability, support, billing (if applicable), and incident response are measured.

A README, repository, mock-up, or deployment URL alone does not establish SaaS readiness.

## Minimum readiness checklist
- [ ] Clear user problem and target audience.
- [ ] Working core user journey.
- [ ] Authentication and authorization appropriate to the data.
- [ ] Input validation, error handling, and rate limiting.
- [ ] Privacy notice and data retention rules where personal data is processed.
- [ ] Secure secrets handling; no secrets in client-side code.
- [ ] Automated tests and CI checks.
- [ ] Accessibility and mobile usability.
- [ ] Monitoring, logs, and incident handling.
- [ ] Backup and restore tested where data is stored.
- [ ] Terms, support route, and pricing/billing disclosures where relevant.
- [ ] Production release and rollback verified.

## Release evidence
For every live claim, record the URL, verification date, tested flows, commit SHA, deployment identifier, and known limitations. If the production environment cannot be inspected, use NOT VERIFIED.
