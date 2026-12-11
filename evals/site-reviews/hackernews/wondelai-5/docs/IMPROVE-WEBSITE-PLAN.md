# Improve Website Plan — Hacker News front page (unofficial concept)

## Context
Page: https://news.ycombinator.com/ (front page). ONE action: open a story's discussion.
Run with no owner present: every "ask the user" question was answered by me as the owner would, from public material only (HN FAQ, guidelines, welcome page, public HN threads found via the Algolia HN search API). No analytics, no visitor research, no traffic numbers. Mode: skills loaded from wondelai/skills (rev 436074a), not the fallback briefs.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (qualitative only) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| — | top-design (optional, after 4) | done | DESIGN.md `## Design Direction` | 2026-12-11 |
| — | obviously-awesome (before 5) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md | 2026-12-11 |
| 8 | design-everyday-things | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | steve-jobs-design-review (optional) | done | WEBSITE.md `## Audit Findings` | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake Q1 | ONE action = open the discussion ("N comments") | Outbound title clicks leave the site; the welcome page calls thoughtful comments "the most important principle on HN". Signup is not pushed: guidelines say "please don't create accounts routinely". |
| 12-11 | Intake Q2-4 | Evidence = public and qualitative; traffic unknown | No analytics available. Low-traffic rule applied: lean on heuristics, write tests, run none. |
| 12-11 | Intake Q5 | Most-heard complaint: "tiny tap targets / hard to read on mobile", then "no dark mode" | Recurs in "Ask HN: How would you re-design Hacker News?" (2023, id 37192945), "Do you think HN needs a new look?" (2014, id 7450496), many "Show HN: dark mode" posts. |
| 12-11 | Intake Q6 | No positioning doc; source owner language from newswelcome/newsguidelines | Owner's own words beat invented copy. |
| 12-11 | P1 (1) | Cut competing CTAs? Keep nav, but demote vote/login; comments link becomes the one filled control per row | One primary per row; nav is navigation, not CTA. |
| 12-11 | P1 (2) | Attack the blocked artery (mobile scan→tap) before the missing link (newcomer orientation) | Severity and frequency: every mobile visit vs first visits only. Both built. |
| 12-11 | P2 | Fix all sev-3 now: tap targets, contrast, search in footer | Severity order, not ease. |
| 12-11 | P3 | New tokens (HN has no design system); keep HN orange #ff6600 and beige #f6f6ef as owned colours | Users protect HN's identity; colours are already "owned" (top-design pillar 4). |
| 12-11 | P4 | Repair typeface: Verdana → IBM Plex Sans + Plex Mono for numerals; budget < 200KB | Verdana meta at 7pt-ish is the readability complaint; Plex keeps a plain technical voice. Two families only. |
| 12-11 | top-design | Signature = "Points ÷ time." + live scatter of the 30 stories | Explains the FAQ's ranking rule in one look, uses only real data, links every dot to a discussion. |
| 12-11 | top-design | Refused: smooth-scroll library, viewport-filling hero, page-load choreography of the list | Density is what users defend; scroll libraries conflict with "no scroll hijacking". |
| 12-11 | Positioning | Category: link aggregator, subcategory "one shared front page for intellectual curiosity" | Alternatives are feeds and subreddits; uniqueness is the shared, human-moderated, non-personalised page. |
| 12-11 | P5 | One-liner: "Links that gratify intellectual curiosity, ranked by readers." Internal problem named: wasting attention on "intensely but shallowly interesting" stuff (welcome page) — kept in the rail, not shouted | HN's voice is understated; a StoryBrand hero banner would be out of character. |
| 12-11 | P5 | Direct CTA = "N comments" per row; transitional CTA = "Read the guidelines" | Skill wants one of each. No "Get started" button: HN has nothing to sell. |
| 12-11 | P6 | Ship now, no test: inline CSS, no images except a 300-byte SVG logo, fonts with display=swap | Already fast; nothing to A/B. |
| 12-11 | P7 | Commander's Intent: "Points ÷ time." | Concrete, unexpected, testable against the page itself. |
| 12-11 | P8 | Undo replaces nothing-at-all: vote shows filled state + inline "unvote" | HN already has unvote; it was the feedback that was missing on a 10px target. |
| 12-11 | Jobs review | Largest problem = density loss (12 stories in fold vs ~25); fixed by tightening rows to 15 | Regulars' top stated value is "information density". |

## Next Actions
- [ ] Run EXP-001..003 (EXPERIMENTS.md) with real traffic — owner: HN team — P1
- [ ] Usability test on 5 newcomers and 5 regulars with the concept — P1
- [ ] Item page (comments) needs the same tap-target/contrast pass; out of scope here — P2
