# Improve Website Plan

## Context
- Page: https://openfga.dev/ (home). Unofficial redesign concept, 2026-12-11. No owner present: every intake question answered by me as the owner would, from public material only.
- Intake answers (as owner):
  1. ONE action: start building with OpenFGA = open the Getting Started path (run the server locally and make a first Check). The in-page Docker command is the same action, shortened.
  2. Conversion problem: no analytics. Public signals only (page, docs, GitHub issues). Hypothesis: visitors see a logo, a slogan ("Fine-Grained Authorization") and a jargon paragraph, and never see what a check *is*.
  3. Visitor input: none private. Used GitHub issues with most comments (search API), the docs' own admissions ("ReBAC might feel odd at first").
  4. Traffic: unknown. Treated as low-to-mid for test sizing; lean on qualitative + heuristic evidence.
  5. Most-heard complaint (inferred): "nobody understands what we do" (ReBAC/Zanzibar jargon), then "will it scale" (perf issues on GitHub).
  6. Positioning docs: none public. Built POSITIONING.md with obviously-awesome first.
  7. Assets: live HTML, logo SVGs, adopter logos (all real, downloaded from openfga.dev/img).

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| opt | top-design (direction + signature) | done | DESIGN.md | 2026-12-11 |
| pre-5 | obviously-awesome | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| opt | steve-jobs-design-review | done (self-review) | WEBSITE.md | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = "Get started" (Getting Started docs). Copy-Docker is the in-page form of the same action. | An OSS infra project converts by first local run; GitHub stars/Slack are follow-ons, not the goal. |
| 12-11 | 1 | Cut competing CTAs: "Join us on GitHub" demoted to text link; Ask AI, Twitter, Slack buttons removed from header. | Current hero has 2 equal-weight buttons + 4 header pills = 6 calls. |
| 12-11 | 1 | Attack the missing link first (no "what is a check" stage) rather than a blocked artery. | No traffic data; the clear structural gap is that the page never shows the product doing its one job. |
| 12-11 | 1 | Accept qualitative + heuristic evidence. | No analytics available; stated in WEBSITE.md. |
| 12-11 | 2 | Fix sev 3 (jargon-first hero, terminal that shows nothing, 6 CTAs) now; backlog sev 1-2. | Severity order, not ease. |
| 12-11 | 3 | Introduce new tokens, keep brand green-to-cyan as the one accent. | Old page uses accent on everything (icons, links, buttons, dot grid) so it means nothing. |
| 12-11 | 4 | Keep a grotesk display (Space Grotesk, close to current), add IBM Plex Sans body + Plex Mono code. Budget <200KB. | Continuity; Plex Mono is the voice of the DSL. |
| 12-11 | pos | Subcategory: "open-source Zanzibar-style authorization" (not new category, not head-to-head "authorization"). | "Fine-Grained Authorization" is a category name, not a value; Zanzibar is known to the best-fit buyer. |
| 12-11 | 5 | Internal problem named: fear of touching permission code that is scattered through services. | Recurring theme in docs ("move authorization logic outside of application code ... easier to audit"). |
| 12-11 | 6 | No hero raster image; signature is HTML/SVG. Two font families, limited weights. | LCP is text. |
| 12-11 | 7 | Commander's Intent: "Write permissions down once; every service asks one question." Concrete carrier: anne / planning folder / new-roadmap doc (OpenFGA's own docs example). | Concrete, true, and reusable from docs. |
| 12-11 | 8 | Constraint over warning: the Check demo only offers valid toggles; copy button gives "Copied" feedback within 0.1s. | Gulf of evaluation. |
| 12-11 | top | No smooth-scroll library (Lenis). | Brief forbids scroll hijacking; high-perf says keep JS light. |

## Next Actions
- [ ] Ship EXP-001 (new hero + live Check) as A/B vs control (owner: web, P1)
- [ ] Add exit question on docs Getting Started: "What almost stopped you?" (owner: maintainers, P1)
- [ ] Measure real CWV on openfga.dev (owner: web, P2)
