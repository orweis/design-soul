# Improve Website Plan

## Context
- Page: https://casbin.apache.org/ (home). Unofficial redesign concept, Round 5. Started 2026-12-11.
- Mode: every skill loaded from /home/user/wondelai/skills (rev 436074a) and run from its SKILL.md; no user present, so the lead answered each decision as the site owner would (below).
- Intake answers (as owner):
  1. ONE action: a developer starts the Get Started guide (install + first `Enforcer`). Transitional: try the model in the browser.
  2. Conversion problem: no analytics available. Public, qualitative evidence only (the page, docs, README, comparison pages).
  3. Visitor input: none. Objections inferred from the docs' own FAQ-like pages ("What Casbin does not do", "Casbin vs OPA/OpenFGA/Cedar/CASL"), which exist because people ask.
  4. Traffic: unknown; assume an OSS docs site with modest traffic, so A/B tests need bold changes and long runs.
  5. Most likely complaint: "nobody understands what we do" (hero says "a powerful and efficient ... library that supports multiple authorization models").
  6. Positioning docs: none public. Built in POSITIONING.md with obviously-awesome before Phase 5.
  7. Assets: live HTML, captures in before/, docs pages.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (qualitative only) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md | 2026-12-11 |
| — | top-design (optional) | done | DESIGN.md Design Direction | 2026-12-11 |
| — | obviously-awesome (added) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief mode, no field data) | METRICS.md, WEBSITE.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md | 2026-12-11 |
| 8 | design-everyday-things | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | steve-jobs-design-review | done (self-review) | WEBSITE.md Audit Findings | 2026-12-11 |

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = "Get started" (docs/get-started). Editor demoted to a text link. | Adoption of a library starts with install + first enforce call. The current hero gives two equal buttons. |
| 12-11 | 1 | Accept qualitative + heuristic evidence (no analytics). | Skill allows it for low/unknown traffic; nothing else exists. |
| 12-11 | 1 | Attack the "missing link" first: the page never shows what Casbin code looks like above the fold. | The product IS a model file + rows + one call; the home page shows a rotating word and logos instead. |
| 12-11 | 1 | Cut: rotating word ("for clouds / web apps"), version-news pill as hero element, three illustration-led feature rows. | Rotating word slows the 5-second read; illustrations carry no information. |
| 12-11 | 2 | Fix sev-3 issues now (two equal CTAs, jargon "PERM metamodel" up front, language picker hidden behind icon grid); backlog sev-1/2. | Run by severity, not ease. |
| 12-11 | 3 | New tokens, not the current system. | Current purple gradient is the generic "AI gradient" top-design names; grayscale hierarchy currently fails (everything centred, equal weight). |
| 12-11 | 4 | Replace Inter-like UI sans: Instrument Serif (display) + IBM Plex Sans/Mono (body/code, one superfamily). | Docs-like content needs a mono; top-design bans Inter for heroes; web-typography recommends Plex Sans+Mono for documentation. |
| 12-11 | Pos | Category: in-app authorization library (subcategory against policy engines like OPA). | Their own comparison page draws exactly this line. |
| 12-11 | 5 | One-liner: "Casbin helps application developers stop hard-coding permissions: write the access rule once, keep the grants as rows, check them with one call." | Passes a read-aloud test; every clause is a documented fact. |
| 12-11 | 5 | Internal problem named: dread of touching scattered permission checks. Stated as a feeling, no claim about anyone's codebase. | SB7 asks for the internal level; no invented data. |
| 12-11 | 5 | No guarantee/agreement plan beyond what is true: Apache-2.0, open source, ASF incubating. | Brief bans invented guarantees. |
| 12-11 | 6 | Static page, 2 font families from Google Fonts with subset text where possible, logos shrunk to 64px tall PNGs, no framework, ~5KB JS. | Keep page light. |
| 12-11 | 7 | Commander's Intent: "Permissions are rows, not code." | Concrete, testable on the page itself. |
| 12-11 | TD | Signature moment: a live ledger in the hero — click a policy row to switch it off and watch `e.Enforce("alice","data2","read")` flip from allow to deny. | It proves the core idea with the README's own example; nothing invented. |
| 12-11 | 8 | Ledger rows are toggles with visible state and instant feedback; toggling again is the undo; a Reset link restores the default. | Undo beats confirmation; feedback < 0.1s. |
| 12-11 | Proof | Use only org-published proof: adopter marks from the site's "Who's using" list, OpenSSF Best Practices "Passing", ASF incubation, GitHub star counts as shown in the site footer. | Brief bans invented proof. |
| 12-11 | TD | Reject top-design's smooth-scroll library and custom cursor. | Brief forbids scroll hijacking/custom cursor; high-perf wants light. |

## Next Actions
- [ ] Run EXP-001 (hero = live ledger + one CTA vs current hero) — owner: web team, P1
- [ ] Add an exit question on docs/get-started: "What almost stopped you from trying Casbin?" — owner: maintainers, P1
- [ ] Measure LCP/CLS on the live build — owner: web team, P2
