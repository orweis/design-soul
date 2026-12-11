# Improve Website Plan

## Context
- Started 2026-12-11. Page: https://www.cerbos.dev/ (home). Unofficial redesign concept; no owner present, so every intake question is answered as the owner would, from public material only.
- Intake answers (owner role-played):
  1. Page: home. ONE action: **book a demo with a Cerbos engineer** ("Book a demo"). The free Hub sign-up ("Try it free") is the single transitional CTA.
  2. Conversion problem / evidence: none quantitative. Public evidence only: the live page, pricing page, docs quickstart, community forum threads on Cerbos vs OPA, the vendor's own comparison briefs. Evidence is **public and qualitative**.
  3. Visitor input: no surveys, chat logs or tickets. Proxy voice of customer = the 12 named testimonials Cerbos publishes (home + pricing) and forum questions ("are cerbos better than opa").
  4. Traffic: unknown. Assume B2B-enterprise level (low thousands/week to home). A/B tests on demo bookings will be slow; lean on bold variants.
  5. Most-heard complaint (inferred): "nobody understands what we do in five seconds" - hero is two abstract imperatives over a category label.
  6. Positioning docs: none public. POSITIONING.md created here (obviously-awesome run before Phase 5).
  7. Assets: live copy, real logo files, customer logo files, published testimonials, published pricing.
- Mode: skills loaded from /home/user/wondelai/skills (not the Brief fallback).

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (qualitative, public evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| + | top-design (optional) | done | DESIGN.md `## Design Direction` | 2026-12-11 |
| + | obviously-awesome (added) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief: budget only, no trace of live site) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done (home page signifiers only; booking flow not reachable) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| + | steve-jobs-design-review | done (self-review) | WEBSITE.md `## Audit Findings` | 2026-12-11 |
Statuses: pending · in-progress · awaiting-evidence · done · deferred: <reason> · skipped: <reason>

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = Book a demo (talk to an engineer). Transitional = Try it free (Hub PoC, $0). | Title says "for Enterprise Software and AI"; Enterprise tier is "Contact us"; header and hero already put the demo first. The page currently has 9 distinct CTAs (Book a call, Book a demo, Try Cerbos, Get a demo, Speak to an engineer, Try playground, Explore integrations, Download ebook, GitHub). |
| 12-11 | 1 | Accept qualitative + heuristic evidence; no analytics. | No access; brief forbids invention. |
| 12-11 | 1 | Attack the missing link first (no "how it works in 3 steps" / no visible plan; price and effort objections unanswered on home), not a blocked artery. | Funnel data unavailable; missing links are visible on the page itself. |
| 12-11 | 1 | Cut the announcement bar (ebook) and "Book a call" vs "Book a demo" duplication. | Competing CTAs; same destination named two ways. |
| 12-11 | 2 | Fix severity 3s now: abstract hero, 3-tab hero that hides 6 of 9 benefit blocks, duplicated testimonial carousel, CTA naming drift. Backlog the 2s. | Fix by severity, not ease. |
| 12-11 | 3 | Introduce new tokens (warm neutral scale + Cerbos yellow 50-900) rather than keep current flat white/black. | Current page has no tinted grays; yellow appears only in illustrations, so the brand color is unused for meaning. |
| 12-11 | 3 | Yellow reserved for the primary CTA and the "verdict" signature; never decorative. | One primary CTA must dominate. |
| 12-11 | 4 | Repair the pairing: Bricolage Grotesque (display) + IBM Plex Sans/Mono (body, code). Drop Poppins. | Poppins geometric body at 15px grey reads faint; Plex Mono gives the policy/log content a native voice; Plex Sans+Mono count as one superfamily. Budget <200KB, 2 weights per face. |
| 12-11 | top-design | Signature moment = "the verdict": a decision record whose ALLOW/DENY word is set as monumental display type, cycling through a human, a service and an AI agent. | It is the product's one output, made visible. Screenshot-worthy, unmistakably an authorization product. |
| 12-11 | top-design | No smooth-scroll library, no custom cursor, no pinned sections. | Brief forbids scroll hijacking and custom cursors; skill's Lenis rule ignored. |
| 12-11 | OA | Category = "authorization layer" (externalized authorization), not "authorization management platform". | "Management platform" puts us next to IGA suites; buyers compare us against in-house if-statements and OPA. |
| 12-11 | 5 | One-liner chosen: "Login decides who someone is. Cerbos decides what they can do." | Repeats after one hearing; reuses the site's own "control what happens after login". Internal problem named: "you can't answer who can do what". |
| 12-11 | 7 | Commander's Intent: every action after login gets a decision you can read and replay. Concrete stat: "<1 ms" decision (published) + "millions of times a day" (published customer quote). | Only published numbers; human-scale via the customer voice. |
| 12-11 | 8 | Replace the hero's tab control (hidden content, weak signifier) with visible content; every CTA states destination. | Signifiers over hidden state. |

## Next Actions
- [ ] Owner: add real exit survey on demo page ("What almost stopped you booking?") (marketing, P1)
- [ ] Run EXP-001 (new hero + verdict) vs control (growth, P1)
- [ ] Instrument demo-form starts vs completes to find a blocked artery (growth, P1)
- [ ] Measure live CWV with a trace (eng, P2)
