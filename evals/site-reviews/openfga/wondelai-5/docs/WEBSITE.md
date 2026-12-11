# Website
Evidence here is **public and qualitative**: the page itself, docs, README, and the most-commented GitHub issues (via public search). No analytics or visitor research exists for this concept.

## Sitemap
Home -> Docs (Getting Started, Modeling, Concepts) -> API -> Blog -> GitHub / Slack. Home is the only page redesigned.

## Page Briefs
### / (home)
- Purpose & primary conversion action: Get started (run locally, first Check).
- Message: Permissions you can read. Write who can do what as a model; every service asks one question.
- CTA: Direct "Get started" · Transitional "Copy the Docker command" (same journey, lower commitment) and "Learn modeling".
- Copy blocks: hero + live Check · adopters · 3-step plan · run it · fit/trust answers · stakes · community · footer.

## Conversion Elements
| Objection (Big 5) | Counter | Placement | Status |
|---|---|---|---|
| Fit: "We use roles, not relationships" | "Roles, relationships and attributes in one model" + docs link to RBAC/ABAC modeling | right after plan | built |
| Fit: "Does it support my stack?" | SDK list (Java, .NET, JavaScript, Go, Python), HTTP + gRPC, Postgres/MySQL/SQLite | fit grid | built |
| Trust: "Who runs this? Will it be abandoned?" | CNCF incubating, Apache-2.0, RFC process, adopters' logos | logo strip + trust card | built |
| Trust/Perf: "Will it scale?" (GitHub issues on tuple growth, DB conns) | Project's own claim "designed to answer checks in milliseconds" + Running in Production guide link. No numbers invented. | fit grid | built (weak: no public benchmark) |
| Effort: "ReBAC feels odd" (docs' own words) | 3-step plan with real DSL; live Check showing a relation path | hero + plan | built |
| Effort: "Running a server is work" | One Docker command, ports explained, in-memory by default | run section | built |
| Price | Free, Apache-2.0 (CO only) | trust card | built |
| Timing | Stakes: every new sharing feature becomes a rewrite (CO only) | stakes band | built |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| Hero says category ("Fine-Grained Authorization") not value; paragraph is jargon | 3 | One-liner in plain words + live Check | built |
| Page never shows the product's one job (a check) | 3 | Signature: interactive Check with relation path | built |
| Terminal widget is an empty black box ("$ # start openfga:") | 3 | Replaced with real command + copy feedback | built |
| 6 competing calls in first screen (2 buttons, GitHub, Twitter, Slack, Ask AI) | 3 | 1 primary + 1 text link in hero; header: one button | built |
| Feature cards are equal-weight walls of text; accent icons meaningless | 2 | Plan (3 steps) + objection grid | built |
| "ReBAC resources" box competes at page end | 1 | Folded into footer "Learn" | built |
| No public perf benchmark to counter scale objection | 2 | Backlog: publish one benchmark | backlog |
| Self-review (steve-jobs): hero demo + headline competed; demo too wide on phone | 2 | see summary5 self_review | fixed |
