# Website

Evidence note: everything here is from **public, qualitative** sources (the live home page, /pricing, docs quickstart, Cerbos community forum, vendor comparison pages). No analytics, no visitor research, no session recordings.

## Sitemap
Home (this concept) · Product (PDP, Hub, Synapse) · Use cases (AI agents, multi-tenant SaaS) · Docs · Pricing · GitHub · Book a demo.

## Page Briefs
### / (home)
- Purpose & primary conversion action: book a demo with a Cerbos engineer.
- Message (from POSITIONING.md): Login decides who someone is. Cerbos decides what they can do.
- CTA (direct + transitional): "Book a demo" (filled yellow, repeated 3x: nav, hero, close) / "Try it free" (text link to Hub PoC, $0 up to 100 MAP).
- Copy blocks: hero + verdict; customer logos; problem (3); plan (3 steps + policy snippet); every identity; audit; customer voices; agreement plan (open source, free tier, cancel anytime); close.

## Conversion Elements
| Objection (Big 5) | Counter | Placement | Status |
|---|---|---|---|
| Trust: "Is this a toy / will it hold in production?" | Named logos (Utility Warehouse, Volkswagen, Culture Amp...), Rob Crowe quote "millions of times a day", open-source Apache-2.0, 4.7k stars | directly under hero; voices section | built |
| Fit: "We already have an IdP / OPA / roles in code" | "Your IdP authenticates. Cerbos decides." + YAML policies instead of a new language + RBAC/ABAC/ReBAC/PBAC | hero subline; plan section | built |
| Effort: "Rewriting authz is a year-long project" | 3-step plan; "one call from your code"; customer: "a five-minute job now" | plan section | built |
| Price: "Enterprise = expensive black box" | PDP free forever; Hub $0 to start; can go back to open-source PDP; cancel any time (all from /pricing) | agreement strip before close | built |
| Timing: "Why now?" | AI agents act on behalf of users and inherit permissions (site's own problem copy) | problem section | built (no fake urgency) |
| Trust (security buyer): "Can I prove it to auditors?" | every decision logged with policy version; supports SOC 2, ISO 27001, HIPAA... readiness (site's wording) | audit section | built |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| 9 distinct CTAs; "Book a call" (nav) and "Book a demo" (hero) name the same thing differently | 3 | One direct CTA "Book a demo", one transitional "Try it free" | fixed in concept |
| Hero states two abstract imperatives; what Cerbos *is* requires reading the eyebrow and subline | 3 | Concrete one-liner + live decision illustration | fixed |
| 6 of 9 benefit blocks hidden behind Security/Engineering/IAM tabs | 3 | Remove tabs; one "every identity" section visible | fixed |
| Testimonial carousel repeats the same 6 quotes 3x in DOM; quotes compete | 2 | 3 chosen quotes, static | fixed |
| Price/effort objections answered only on /pricing | 3 | Agreement strip on home | fixed |
| No "how it works" plan; architecture section names 4 components (PAP/PDP/PEP/Synapse) jargon-first | 2 | 3-step plan in plain verbs; components named after | fixed |
| Seasonal logo (Santa hat) and announcement bar push hero down 48px | 1 | Use plain logo; cut bar | fixed |
| Live page weight / CWV not measured | ? | Trace needed | not checked |
| Steve Jobs review (self): "verdict" panel and hero copy carry the page; customer voices block felt like a template row | 2 | Rebuilt as one dominant quote + two small (see self-review) | fixed |

## Lead Capture
Not in scope. Transitional CTA is the free Hub tier, not a gated ebook.

## Self-review (top-design rubric + steve-jobs-design-review)
- **Before fix:** Typography 8, Composition 6, Motion 6, Color 7, Details 7 = 6.85 (~7, "Professional"). Quick Diagnostic yes on 9/12 (no: scroll feels custom - deliberately excluded; composition tension only in hero; identity section screenshot-unworthy).
- **Jobs review:** Promise = "Login decides who, Cerbos decides what." The hero keeps it. The weakest surface was the three identical "people / services / AI agents" cards: a template row that repeated the hero's idea with less force. Verdict: not done. Cut list: the card grid. Fix list: say the three identities as type.
- **Fix:** replaced the card grid with three monumental words (People, Services in muted ink; AI agents in ink with the yellow mark), one line of meaning each. Also: headline was wrapping to 3 lines at 1440 (fixed to 2), verdict panel no longer overlaps the headline, logo strip normalised to one tone, mobile verdict meta stacked.
- **After fix:** Typography 8.5, Composition 7, Motion 6, Color 7, Details 7.5 = 7.3 (~7). Steve Jobs: 5/7 rows pass -> 7.
