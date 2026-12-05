# System Architecture

## 1. Product model
The target is one governed ecosystem with nine separate products. They are not to be collapsed into one repository or treated as nine names for one application.

1. **DR-DK SOVEREIGN AI OS** — governance, identity boundaries, policy registry, event coordination, and audit.
2. **Command Center** — operational dashboard for service status, releases, incidents, and task progress.
3. **Learning Journey** — learning resources, tutorials, courses, and build documentation.
4. **DK-IDEAS-GODOWN** — controlled idea and project intake warehouse.
5. **Private Vault** — protected private records and encrypted secret storage.
6. **Video Studio** — video production and creator workflow product.
7. **DR-DK-NEWS-BLOG** — editorial, news, and publishing product.
8. **DK-SHOP** — product catalogue, commerce, and marketplace experience.
9. **DK-CHAT-AI** — Diamond King conversational AI experience.

These are product roles and roadmap targets. A product is not considered live merely because it appears in this registry.

## 2. Shared platform, separate boundaries
The target architecture may share:
- A central identity provider using standard OIDC/OAuth flows.
- A versioned policy and product registry.
- A task/event identifier and append-only audit trail.
- Reusable design tokens and navigation contracts.
- Approved service-to-service interfaces.

Each product must retain:
- Its own repository and release lifecycle.
- Explicit ownership and scoped permissions.
- Separate configuration and environment boundaries.
- Tests appropriate to its code and runtime.
- A documented rollback and recovery path.

A shared database must not mean unrestricted shared access. If a common data platform is adopted, use tenant-aware schemas or equivalent isolation, least-privilege roles, and auditable access controls.

## 3. Security boundaries
- Never commit passwords, API keys, access tokens, private keys, or recovery codes.
- Use GitHub Actions secrets, a managed secret store, or a suitable OIDC-based short-lived credential flow.
- Private Vault data must not be copied into public repositories, public Wiki pages, logs, or task payloads.
- Never grant one product broad access to another product's data by default.
- Third-party code must retain its licence, copyright notices, and provenance.

## 4. Integration maturity
Mark each integration as one of:
- PROPOSED
- IMPLEMENTED
- TESTED
- LIVE_VERIFIED
- BLOCKED

Only LIVE_VERIFIED may be described as live, and it must include a dated verification record.
