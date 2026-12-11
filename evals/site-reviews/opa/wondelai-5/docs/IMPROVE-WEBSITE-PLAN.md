# Improve Website Plan

## Context
- Page: https://www.openpolicyagent.org/ (home). Unofficial redesign concept, round 5. Started 2026-12-11.
- Mode: skills loaded from /home/user/wondelai/skills (revision 436074a) and run in full mode; no user present, so every
  "Decide with the user" question is answered by me as the owner would, from public material only.
- Intake answers (as owner):
  1. Page: home. ONE action: **run a policy in the Rego Playground** (play.openpolicyagent.org). Transitional: read the docs introduction.
  2. Conversion problem: visitors meet code and banners before a statement of what OPA is; no primary button in the hero. Evidence: the page itself + public issues; no analytics.
  3. Visitor input: none private. Public: GitHub issues about Rego errors/getting-started confusion (#532, #4263, #6393, #6480), ADOPTERS.md, docs intro, ecosystem and support pages.
  4. Traffic: unknown. Assume enough for a bold A/B on the home page; otherwise lean on qualitative (Phase 1 decision 3).
  5. Most-heard complaint (inferred): "Rego is hard / where do I start" — routes Phase 5 and 8 forward.
  6. Positioning docs: none public beyond docs intro; POSITIONING.md created here.
  7. Assets: live HTML, logo PNG, adopter logos (inline SVG on home page), Playground examples and API.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | top-design (optional, inserted) | done | DESIGN.md `## Design Direction` | 2026-12-11 |
| — | obviously-awesome (inserted before 5) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief mode: budget only, no field data) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | steve-jobs-design-review (self-review) | done | WEBSITE.md `## Audit Findings` | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = open the Rego Playground. Docs intro = transitional CTA. Slack, GitHub, survey, KubeCon demoted. | The site's own hero already says "Run your first Rego policy!"; Playground needs no install and is the shortest path to value. Docs is the next step for the not-yet-ready. |
| 12-11 | 1 | Accept qualitative + heuristic evidence (no analytics). | No access; brief says so. |
| 12-11 | 1 | Attack the missing link first: there is no hero statement and no hero button. | Highest-traffic surface with no conversion element at all. |
| 12-11 | 1 | Use adopter logos only where the org name is also in ADOPTERS.md (11 of 16). Label with ADOPTERS.md's own wording. | Nothing false: the five others are shown on the site but I could not verify a public statement. |
| 12-11 | 2 | Fix sev-4/3 now: no headline, no CTA, "Loading..." placeholders, empty video box, mobile blank fold + code overflow, icon-only nav. Backlog: search UX, dark mode parity. | Severity order, not ease. |
| 12-11 | 3 | New tokens (not current Docusaurus theme). Grayscale first; colour only for the decision (allow/deny) and one accent. | Current page has no system to extend; concept is free-standing HTML. |
| 12-11 | 4 | Replace Inter with Space Grotesk (display+body) + JetBrains Mono (code, verdict). Budget <200KB, 2 families, latin subset via Google Fonts. | top-design bans Inter for hero; web-typography wants ≤2 families and a budget. |
| 12-11 | top-design | Signature moment = the Decision Console in the hero: change the request, watch the verdict flip. | It is OPA's actual product loop (input → policy → decision), not decoration. |
| 12-11 | Positioning | Category: general-purpose policy engine (existing category, head-to-head). | The docs already use it; new-category tax not worth it. |
| 12-11 | 5 | One-liner chosen: "OPA takes the rules out of your code: your software asks, OPA decides." Internal problem named: "every rule change is a code change, and nobody can say for sure what the rules are." | Passes repeat-after-one-hearing; internal problem inferred from docs' "decouple" message — unvalidated. |
| 12-11 | 6 | No field CWV data; set a budget (≤1 render-blocking CSS, fonts ≤2 families, no JS framework, SVG logos, ~<350KB page). | Brief-only phase. |
| 12-11 | 7 | Commander's Intent: "Take the rules out of your code." Concrete: show the real payments rule and its verdict. Unexpected: "default allow := false" — everything is denied until a rule says yes. | Real Rego idiom; no invented stats (OPA publishes none on the home page). |
| 12-11 | 8 | Console uses segmented controls (constraint: only valid inputs) instead of free-text JSON; instant verdict feedback; "Run it for real" link opens the same policy in the Playground. | Error prevention > error messages on a home page. |

## Next Actions
- [ ] Ship variant B (after5) as EXP-001 against current home (owner: website maintainers, P1)
- [ ] Add exit question on the home page: "What stopped you trying OPA today?" (owner: maintainers, P1)
- [ ] Confirm adopter-logo usage with the five orgs not in ADOPTERS.md, or keep them out (owner: maintainers, P2)
- [ ] Measure CWV on the live site with field data (owner: maintainers, P2)
