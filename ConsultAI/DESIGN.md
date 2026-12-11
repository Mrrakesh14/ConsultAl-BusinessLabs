# Design
## Business objective
Reduce time spent locating product facts, replying to customers and translating meetings into proposals. Avoid expensive custom work when a documented setting suffices.
## Architecture
```mermaid
flowchart LR
 UI --> Gateway
 Gateway --> Brain[Python Knowledge API]
 Gateway --> Inbox[TypeScript Inbox]
 Gateway --> Scope[Python Scope]
 Inbox --> Brain
 Scope --> Brain
 Brain --> SQLite
 Brain --> Claude
 Inbox --> Claude
 Scope --> Claude
```
## Decisions
SQLite and JSON persistence keep local setup small. Retrieval uses lexical chunk overlap, not a semantic vector database; this is a deliberate prototype tradeoff. Sitemap sync persists article checkpoints, skips known lastmod values and removes missing articles after a nonempty sitemap. Same-host screenshots can be described by Claude; external CDN images are not processed. Daily sync is opt-in. Expert answers become local knowledge. Claude generates grounded responses; citations are not independently verified.
Inbox uses deterministic category routing and approved replies as style examples. Exact text equality defines unchanged; unknown knowledge resets the streak. Twenty unchanged how-to replies flag eligibility only. Real sending and automatic sending are disabled. Scope stages extract transcript chunks, query knowledge, assess feasibility and generate structured estimates. Follow-ups use the latest approved baseline. Pricing is illustrative USD hourly rate, not a binding quote.
## Risks and next steps
No authentication, tenant isolation, live email, MCP, semantic embeddings, full screenshot coverage, formal prompt rollback, or production deployment. Use only local synthetic data. Add schema validation to all model outputs, robust crawler retry/checkpoint reporting, citation verification, real reviewer identity, model comparisons, regression gating, and approved-only export before production. Model choice is configurable but not empirically justified yet.
