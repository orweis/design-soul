# Website

> All evidence in this journey is **public and qualitative**: the live page, authzed.com product/pricing/about pages, and public Hacker News comments about SpiceDB (2024-2026). No analytics, surveys, recordings, or sales notes were available.

## Sitemap
Home (this concept) -> Pricing, Docs, SpiceDB, Use cases, Customer stories, Book a demo, Sign in.

## Page Briefs
### / (home)
- Purpose & primary conversion action: Book a demo.
- Message: "One permissions system for every app and every AI agent — run for you." Commander's Intent: "Revoked means revoked."
- CTA: Direct = Book a demo. Transitional = Run SpiceDB locally (open source).
- Copy blocks: hero + revocable check demo · logos · the if-statement villain (before/after) · what it's for (agents, RAG, multi-tenant, sharing) · proof (OpenAI, Turo, Reddit) · plan (3 API calls) · how to run it (4 options) · final CTA.

## Conversion Elements
| Objection (Big 5) | Evidence (public) | Counter | Placement | Status |
|---|---|---|---|---|
| Fit: "Do I need a Zanzibar system, or are my if-statements fine?" | Cloud page's own before/after code; HN "authorization isn't as niche as it once was" | Show the if-statement tower vs one checkPermission | Right after logos | done |
| Effort: "Another stateful service to run and keep in sync" | HN: "asking every self-hosted customer to run another stateful service"; SpiceDB dev: pain point is "writing relationships... to both the application database and the permissions database" | "We run it" + 3-call plan; name the sync work honestly ("you write relationships, we run the database") | Plan section + run-options | done |
| Trust: "Will stale permissions leak?" | Home copy on ZedTokens; HN staleness thread | Revocable demo + "Revoked means revoked" + ZedTokens line | Hero + AI section | done |
| Trust: "Who else runs this?" | Logos, OpenAI 37B docs, Turo, Reddit, Redpanda quotes | Logo row + 3 named quotes, one proof band, not four scattered | Mid-page | done |
| Price/Fit: "Is the open source enough?" | /pricing lists OSS free, Cloud, Dedicated, Self-hosted | Four run options side by side, OSS first and free | Before final CTA | done |
| Trust (implicit): vendor lock-in | Redpanda quote: "Vendor lock-in was an issue... open source part was very attractive" | CO only: "Apache-2.0. Run it yourself any time." | Run options | done |
| Timing | none found | not addressed — no genuine urgency exists; none invented | — | n/a |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| Hero H1 "AuthZ Infrastructure for the AI Era" is a category slogan; doesn't say what you get or who runs it | 3 | H1 states the job; sub says "AuthZed runs SpiceDB for you" | done |
| Two equal outline buttons in hero (Book a demo / Learn more); no filled primary anywhere | 3 | One filled primary; transitional as text link | done |
| Story told four times (AI, Cloud, SpiceDB, use cases) each with its own case-study card + CTA | 3 | One spine: problem -> proof -> plan -> options | done |
| Offer choice (OSS/Cloud/Dedicated/Self-hosted) absent from home | 3 | Add run-options row | done |
| Podcast announcement bar takes the top 44px | 2 | Cut from home | done |
| Six-card "managed cloud" grid of near-equal features | 2 | Collapse into plan + run options | done |
| Newsletter form in footer competes with demo | 1 | Kept as plain link in footer | done |
| Chat bubble overlaps content at the fold | 1 | Not reproduced in concept | done |
| (steve-jobs review) Demo panel answer must be the loudest thing after H1 | 2 | Enlarged answer, accent only there | done |
| Performance (CWV) not measured | — | Owner to run Lighthouse/CrUX | open |

## Self-review (top-design rubric + steve-jobs-design-review), 2026-12-11
- top-design before fix: Typography 7, Composition 7, Motion 5, Colour 7, Details 7 -> **6.6**. Quick Diagnostic 8/12 (no smooth scroll by choice; motion is load stagger + one interaction).
- Steve Jobs review: One Thing = "book a demo after believing revocation is real". Cold read: hero clear, ONE primary. Biggest problem: the signature only pays off if you click — a scanner (or a screenshot) sees `true` and never sees the revoke. Also the decorative outlined "false" in the final band was meaningless ornament. Verdict before fix: not done.
- Fix: added a second beat under "Revoked means revoked." — the same check after `DELETE team:support#member@agent:support-bot`, with a giant coral `false` and the ZedToken freshness note — so the page tells the true -> false story by scroll, no click needed. Cut the ghost "false". Rebalanced logo sizes; fixed mobile overflow from long relationship strings.
- top-design after fix: Typography 7.5, Composition 7.5, Motion 5, Colour 7.5, Details 7 -> **7.0**.
