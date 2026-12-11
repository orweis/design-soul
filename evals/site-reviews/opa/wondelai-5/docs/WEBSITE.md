# Website

Evidence: public and qualitative only (the live page, captures in ../../before/, docs, ADOPTERS.md, ecosystem/support pages, GitHub issues). No analytics, no visitor research, no tests run.

## Sitemap
Home · Docs · Playground (external) · Ecosystem · Projects (Regal, Gatekeeper, Conftest) · Community/Slack · Blog · Support · Security. Concept touches only Home.

## Page Briefs
### / (home)
- Purpose & primary conversion action: get an evaluator to run a real policy in the Rego Playground.
- Message (from POSITIONING.md): "Take the rules out of your code. Your software asks, OPA decides."
- CTA: direct "Run a policy in the Playground"; transitional "Read the introduction" (docs).
- Copy blocks: hero + Decision Console → adopters (ADOPTERS.md wording) → one engine, four enforcement points (real policies, real Playground outputs) → three-step plan (write / query / enforce+audit) → stakes (rules in code vs rules in OPA) → closing CTA + community → footer.

## Conversion Elements
| Objection (Big 5) | Counter | Placement | Status |
|---|---|---|---|
| Effort: "Rego looks hard; where do I start?" (issues #532, #4263, #6393, #6480 show confusion about errors and early examples) | CO-only: a 6-line rule you can operate in the hero without installing anything; Playground link carries the same rule | hero | built |
| Fit: "Is this just for Kubernetes?" | Four tabs, each a real policy + input + output: API, Envoy, Kubernetes, AI agent tool calls | section 3 | built |
| Trust: "Is it production-grade and maintained?" | CNCF Graduated; adopters named in ADOPTERS.md; Apache 2.0 | hero eyebrow + logos row + footer | built |
| Price: "What does it cost?" | Open source, Apache 2.0; commercial support listed on /support (not vetted by OPA) | footer + plan step | built (licence only) |
| Timing: "Why now?" | Agent tool-calling policy example (real tab on current site) | section 3 tab 4 | built, light touch |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| No headline or value statement in the hero; the only H1 is a code comment | 4 | 2-line H1 + one-sentence subline | fixed in after5 |
| No primary CTA button anywhere above the fold | 4 | One filled button to Playground + text link to docs | fixed |
| Two banners (survey, KubeCon) compete for first attention | 3 | Moved to a one-line "News" row near the footer | fixed |
| "Loading..." placeholders visible in hero and examples | 3 | Static, pre-computed outputs (from the real Playground) shown at once | fixed |
| Mobile: ~300px blank above the fold sentence; code overflows right edge | 3 | Stacked layout, code wraps / scrolls inside its own box | fixed |
| Video area renders as an empty blue box | 2 | Replaced with a text link to the KubeCon talk | fixed |
| Logo wall unlabeled | 2 | Labelled with ADOPTERS.md wording, linked | fixed |
| Abstract heading "Context-aware, Expressive, Fast, Portable" | 2 | Replaced with "One engine. Every place a decision happens." | fixed |
| Bottom cards: Playground, Slack, Contribute at equal weight | 2 | Playground promoted to the closing CTA; Slack/GitHub become secondary | fixed |
| Self-review (top-design + steve-jobs): the verdict, the point of the console, disappeared in the squint test | 3 | Verdict made a full-width filled ALLOW/DENY band, 64px word | fixed |

## Lead Capture
Not applicable (open-source project; no email capture invented).
