# Improve Website Plan

## Context
- Site: https://www.descope.com/ (home page only). Unofficial redesign concept, round 5. Started 2026-12-11.
- Mode: every skill loaded from /home/user/wondelai/skills (rev 436074a) and run in full mode, not the Brief fallback. No user present: every "Decide with the user" question was answered by me as the owner would, from public material only, and logged below.
- Intake answers (as owner):
  1. Page: home. ONE action: **start on the Free Forever plan** ("Start free" -> sign-up). See D1.
  2. Conversion problem in our words: the home page says everything (4 identity types, 6 use cases, 3 tabs, 11 auth methods, 9 quotes, 4 framework groups) and so a visitor remembers nothing. Two equal CTAs in the nav (Sign up / Book a demo), two in the hero (Sign up / Video overview), a third family at the bottom (Speak with us). No analytics available.
  3. Visitor input: public only. G2 + AWS Marketplace review snippets (via web search), Descope's own published case studies and quotes. No exit surveys, tickets, recordings. GitHub issues could not be read from this session.
  4. Traffic: unknown. Assume enough for A/B on the hero, not for multivariate.
  5. Most-heard complaint (inferred): "nobody understands what we do" in 5 seconds: the hero sub is 47 words and 4 jargon terms (IAM, agentic, MCP, 360°).
  6. Positioning docs: none public; built POSITIONING.md from obviously-awesome.
  7. Assets: live copy, live HTML, captures in ../before/, pricing page.
- Skip heuristics: none skipped. Phase 4 body text on live site is ~16-18px but measure on hero sub is ~95ch, so Phase 4 runs.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence only) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| + | top-design (optional, after 4) | done | DESIGN.md Design Direction | 2026-12-11 |
| + | obviously-awesome (before 5) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief: budget only, no trace of live site) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done (home page only; sign-up flow not reachable without an account) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| + | steve-jobs-design-review (optional, before relaunch) | done | WEBSITE.md Audit Findings | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake/1 | D1. ONE action = "Start free" (Free Forever plan). Book a demo demoted to a text link "Talk to sales" in nav + closing band. Video overview cut from hero. | Free Forever ($0, 7,500 MAUs, all auth methods, no overages) is the lowest-effort path and the live hero already puts Sign up first. Demo serves Enterprise only; it stays reachable but does not compete. |
| 12-11 | 1 | D2. Attack the "missing link" first: there is no step between "I'm curious" and "Sign up" that shows what building in Flows feels like. | The product's unique attribute (visual flows) appears on the live page only as a blurred decorative diagram. |
| 12-11 | 1 | D3. Accept qualitative + heuristic evidence; no A/B ran. | No analytics. Brief forbids running tests. |
| 12-11 | 2 | D4. Fix all severity 3-4 now (hero overload, CTA competition, carousel-hidden proof, 11-card auth-method carousel); backlog the 2s. | Run by severity, not ease. |
| 12-11 | 3 | D5. Introduce new tokens rather than reuse the live dark theme; keep brand gradient colours (#0081B3 -> #00FFFF -> #6FEF2D) and ink #0A101A from the real logo. | The real logo file on the site is dark-ink-on-light; a light page lets it be used untouched. |
| 12-11 | 4 | D6. Replace the live sans with Bricolage Grotesque (display) + IBM Plex Sans/Plex Mono (text, labels). | top-design forbids generic UI faces for the hero; Plex Mono gives flow nodes a code voice. Plex Sans+Mono count as one superfamily for the "two families" rule. Budget < 200KB via Google Fonts subsets, 3 weights. |
| 12-11 | top-design | D7. Signature moment = an editable login flow in the hero: press "+ Passkeys", "+ Enterprise SSO", "+ AI agent consent" and the flow redraws while a "your app code" counter stays at "0 lines changed". | The one thing only Descope can say ("change auth without touching your codebase") made touchable. Illustration, not a screenshot. |
| 12-11 | OA | D8. Category = customer identity (CIAM), subcategory framing "visual-workflow CIAM". Not a new category. | Buyers already search CIAM / Auth0 alternatives (footer has 9 "vs" pages). |
| 12-11 | 5 | D9. One-liner chosen: "Descope lets product teams change login, SSO and agent access by redrawing a flow, not shipping a release." Internal problem named: "auth that eats your sprint". | Passes repeat-after-one-hearing; keeps customer as hero. |
| 12-11 | 5 | D10. Direct CTA "Start free"; transitional CTA "Read the 5-minute quick start"? -> rejected: no published duration. Final: "Read the quick start". | No invented numbers. |
| 12-11 | 7 | D11. Commander's Intent: "Your login can change without a release." Human-scale proof: You.com customer SSO "usually takes weeks but we were done in 15 minutes". | Real, published, specific. |
| 12-11 | 6 | D12. Ship-now performance budget: no JS framework, one inline script < 6KB, SVG logos, 3 font weights, no hero raster. | Brief: keep it light. |
| 12-11 | 8 | D13. Constraint over error: the hero flow editor toggles (cannot create an invalid flow; each chip adds/removes a node; a Reset is always visible). | Undo over confirmation. |
| 12-11 | - | D14. Cut the post-quantum announcement bar. | Unrelated to the ONE action; pushes the hero down 42px. |
| 12-11 | - | D15. No smooth-scroll library (top-design pillar 5) | Brief forbids scroll hijacking; native scroll kept. |

## Next Actions
- [ ] Run EXP-001 (hero rewrite + flow editor) as the first A/B (owner: web team, P0)
- [ ] Add exit survey "What's stopping you from starting free today?" on home (owner: growth, P0)
- [ ] Read descope-js / descope-* GitHub issues for objection mining (owner: DevRel, P1; not possible from this session)
- [ ] Lighthouse trace of the live page to fill CWV baselines (owner: web, P1)
