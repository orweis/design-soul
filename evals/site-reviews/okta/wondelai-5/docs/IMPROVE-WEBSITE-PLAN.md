# Improve Website Plan

## Context
- Site: https://www.okta.com/ (home page only). Started 2026-12-11. Unofficial concept; no owner present.
- Intake answered as the owner would, from public material only (decision log below).
- Evidence is public and qualitative: the live page and captures in `before/`, okta.com pricing, free-trial, AI-agents and customers pages, and public review summaries (G2, Capterra, AWS Marketplace, Software Advice). No analytics, no traffic numbers, no visitor research.

### Intake answers (as owner)
1. Page: home. ONE action: **Talk to an expert** (contact sales). Transitional: the 8-question AI readiness assessment Okta already publishes.
2. Conversion problem: hero is a rotating carousel (3 slides) with two equal CTAs ("Dive deeper", "Contact sales") plus header "Free trial"/"Contact us", a masterclass bar and a phone number: 6 asks above the fold. Headline "Bring agents out of the shadows" names no product and no outcome. No analytics available.
3. Visitor input: public reviews only. Recurring themes: price high and not transparent, add-on SKUs, complex setup, uneven support; praise for login experience and security.
4. Traffic: unknown; assume high (global enterprise brand), so A/B tests can reach significance.
5. Most-heard complaint (inferred): "what exactly do you sell me, and what does it cost?"
6. Positioning docs: none public; built in POSITIONING.md from Okta's own product pages.
7. Assets: okta.com pages, logos and quotes Okta publishes.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public evidence only) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| + | top-design (optional) | done | DESIGN.md Design Direction | 2026-12-11 |
| + | obviously-awesome (added) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief mode) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done (home page only; forms not in scope) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| + | steve-jobs-design-review | done (self-review) | WEBSITE.md Audit Findings | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | Mode: skills loaded and used directly, not Brief fallback (except Phase 6: brief only, per trial brief). | Skills present on disk. |
| 12-11 | 1 | ONE action = Talk to an expert (/contact-sales/). | Best-fit buyers are enterprises (Okta: "two thirds of the Fortune 100"); the AI-agent product page itself offers only "Talk to us". The free trial covers Workforce Starter, not agent governance, so it cannot be the main ask on an agent-led page. |
| 12-11 | 1 | Transitional CTA = AI readiness assessment (8 questions). | Okta already publishes it; lowest commitment that stays on the agent story. |
| 12-11 | 1 | Free trial and price kept, demoted to one text line in the Price counter. | Price is the #1 public objection; Okta publishes $6/user/month Starter and a 30-day trial. Showing it answers the objection without competing with the main button. |
| 12-11 | 1 | Attack the missing link first (no proof or price at the point of doubt), not a blocked artery. | No traffic data to find arteries; the missing counters are visible on the page. |
| 12-11 | 1 | Accept qualitative + heuristic evidence. | No analytics exist for this exercise. |
| 12-11 | 2 | Fix severity 3-4 now: carousel hero, competing CTAs, vague headline. Backlog: nav depth, locale menu. | Fix by severity, not ease. |
| 12-11 | 3 | Introduce new tokens rather than reuse Okta's current gradient system. | Current page leans on blue-purple gradients and photography to create hierarchy; fails grayscale. |
| 12-11 | 4 | Repair the pairing: Instrument Serif (display) + IBM Plex Sans (text); system mono for labels. Budget < 200 KB of fonts. | Okta's own face is proprietary; a serif display gives the scale contrast top-design asks for; Plex is a workhorse with tabular figures. |
| 12-11 | + top-design | Signature moment = "the register": people and agents on one list, one unowned agent, a real switch that revokes it. | It is the product promise (name, owner, off switch) made physical, and the thing a visitor would screenshot. |
| 12-11 | + obviously-awesome | Category: head-to-head in identity security, with AI agents as the timely wedge, not a new category. | Okta already owns "identity"; a new category would pay an education tax. |
| 12-11 | 5 | One-liner chosen: "Okta gives every person and every AI agent in your company a name, an owner and an off switch." | Passes repeat-after-one-hearing; uses Okta's own claims (register agents, assign human owners, kill switch). |
| 12-11 | 5 | Internal problem the copy names: "You can't answer the simplest question about your agents: who let this in?" | Okta's four blueprint questions are the external problem; the internal one is the embarrassment of not knowing. |
| 12-11 | 6 | No triage needed; ship lean: 2 font families, no hero photo, logos as small PNG/SVG, no JS framework. | Before page hero is a large generated photo inside a carousel. |
| 12-11 | 7 | Commander's Intent: "No agent without an owner." | Simple, concrete, testable. |
| 12-11 | 8 | Constraint over warning: the switch in the register undoes itself on a second press, with live status text. | Undo beats confirmation (design-everyday-things). |

## Next Actions
- [ ] Run EXP-001 (hero rewrite + single CTA) on real traffic (owner: Okta web team, P1)
- [ ] Collect real objections: one-question exit survey on /contact-sales/ (owner: CRO lead, P1)
- [ ] Measure CWV on the live build with RUM (owner: web eng, P2)
