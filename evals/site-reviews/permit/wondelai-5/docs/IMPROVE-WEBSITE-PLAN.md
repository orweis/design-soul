# Improve Website Plan

## Context
- Started 2026-12-11. Unofficial redesign concept of the Permit.io home page (https://www.permit.io/). No owner available: every intake and decision question is answered by the lead "as the owner would", from public material only.
- Mode: skills loaded from /home/user/wondelai/skills (rev 436074a), not the Brief fallback.
- Intake answers:
  1. Page: home. ONE action: **Start building free** (create a free Community workspace at app.permit.io). Reason: the company says "Developers first", the Community plan is "Free Forever", and the docs quickstart begins with sign-up. Book a demo stays, but only once, in the nav and in the closing band.
  2. Conversion problem (owner's words, inferred): the page sells three things at once (core authorization, Software Factory Security, Nexus PDP) and asks for three actions in every section. Evidence: the page itself (15 sections, 3 CTAs repeated 11 times), public comments. No analytics.
  3. Visitor input: public only. HN comments 2023-2025, permitio/opal GitHub issues, the customer quotes Permit publishes. Qualitative.
  4. Traffic: unknown. Assume mid traffic; bold tests only.
  5. Most-heard complaint (inferred from HN: "Yet another authz provider. I can't keep up"): "nobody understands what you do / how you differ".
  6. Positioning docs: none public. Built POSITIONING.md with obviously-awesome first.
  7. Assets: live copy (before-text.txt), captures, pricing, customers, about, docs quickstart, Node SDK docs, real logos and artwork.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| opt | top-design (concept) | done | DESIGN.md Design Direction | 2026-12-11 |
| opt | obviously-awesome | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief; no field data) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done (home page only; signup flow not reachable) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| opt | steve-jobs-design-review + top-design score | done | WEBSITE.md Audit Findings | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = Start building free | Free-forever Community tier; dev-first company; quickstart starts at sign-up. Demo is the second path for enterprise, kept in nav + closing band only. |
| 12-11 | 1 | Accept qualitative + heuristic evidence | No analytics, no traffic numbers. Stated in WEBSITE.md. |
| 12-11 | 1 | Attack the "what is this / why you" artery first (5-second clarity), not a missing link | The hero "Runtime Access Control for the AI Era" is a slogan; the category ("authorization as a service") is in small right-aligned grey text. |
| 12-11 | 1 | Cut CTAs per section from 3 to 1 | 11 groups of "Start building / Book a demo / Talk with our engineers". A page with three CTAs has no goal (skill). |
| 12-11 | 2 | Fix sev 4/3 now: hero legibility over photo, CTA competition, section sprawl; backlog the rest | Fix by severity, not ease. |
| 12-11 | 3 | Introduce new tokens rather than keep current system | Current dark navy + purple gradient + orange is the generic "AI gradient" that top-design names; the brand's real owned assets are the Akita orange and the purple collar. |
| 12-11 | 3 | Grayscale first: hero reads by size alone (code line at 5-6x body) | Refactoring UI. |
| 12-11 | 4 | Replace typefaces: Bricolage Grotesque (display+body) + JetBrains Mono (code). Two families, <200KB | top-design bans Inter-class faces for hero; one sans family + one mono keeps the payload small (Phase 6). |
| 12-11 | pos | Category = subcategory: "authorization as a service" (fine-grained authorization) | Existing category ("authorization") is understood by devs; "Runtime access control for the AI era" would be a new category with education tax. |
| 12-11 | pos | Agents are a value theme inside the core story, not the headline | Trend-abuse warning in obviously-awesome: the positioning must make sense without the trend. |
| 12-11 | 5 | One-liner: "Permit gives your app one permission check, and runs it in your network, for every user, service and AI agent." | Repeats after one hearing; names the internal problem nearby. |
| 12-11 | 5 | Internal problem named: dread of reopening auth code for every enterprise deal | Not stated on current page. |
| 12-11 | 5 | Direct CTA "Start building free", Transitional CTA "Read the quickstart" | Storybrand: one Direct + one Transitional. |
| 12-11 | 7 | Commander's Intent: "One check. Every caller." Concrete form: the literal permit.check() line | Code is the most concrete thing a developer can see. |
| 12-11 | 7 | Human-scale stat: Rivulis quote "we would waste 30% of our valuable development time on managing permissions" | Real published quote; a stat about a team's week, not a market. |
| 12-11 | 8 | Constraint over warning: no forms on the home page; the copy-to-clipboard install line gives 0.1s feedback ("Copied") | Only conversion flow on the home page is the click-out; signup lives at app.permit.io. |
| 12-11 | top-design | Signature moment = the live check line: the subject slot cycles human -> service -> agent while action/resource stay fixed and the decision + reason update | It is the product's whole idea in one screenshot. |
| 12-11 | top-design | No smooth-scroll library, no custom cursor | Brief forbids scroll hijacking; high-perf wants light JS. |

## Next Actions
- [ ] Run EXP-001 (hero rewrite + single CTA) as the first A/B (owner: growth, P1)
- [ ] Add exit survey "What's stopping you from starting today?" on home (owner: marketing, P1)
- [ ] Get field CWV for current page from CrUX (owner: web, P2)
- [ ] Audit signup flow at app.permit.io with design-everyday-things (owner: product, P2)
