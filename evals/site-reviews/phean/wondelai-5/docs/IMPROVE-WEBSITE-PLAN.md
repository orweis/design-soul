# Improve Website Plan

## Context
- Site: https://phean.ai/ (home page only). Unofficial redesign concept, round 5. Started 2026-12-11.
- Mode: skills loaded from `/home/user/wondelai/skills/` (rev 436074a) and run directly, not from the Briefs.
- No owner is present. Every "decide with the user" question is answered below as the owner would, from public material only (home page, docs, llms.txt, sign-up page, launch blog post by Or Weis, 20 Nov 2026). GitHub API was not reachable from this session.
- Intake answers (as owner):
  1. Page: `/`. ONE action: **connect your first agent** (sign up → workspace → approve an agent in the browser). Claude Code users take the same action through the one-line `claude mcp add` command.
  2. Conversion problem: no analytics available. Public evidence only: a very long page (≈10 sections, 5 use-case tabs, 7 distinct CTAs) that explains everything twice.
  3. Visitor input: none. Founder's own launch post ("tell me what breaks") and the product's own copy are the closest thing to voice-of-customer.
  4. Traffic: unknown; assumed low (launched three weeks ago). Leans on qualitative and heuristic phases; tests must be bold.
  5. Most likely complaint: "I don't get what it is versus a task tracker / my agent's own chat." (category "decision center" is invented).
  6. Positioning docs: none published; built in POSITIONING.md (obviously-awesome) before Phase 5.
  7. Assets: live copy, CSS tokens, the eight real illustrations under `/marketing/`.

## Phase Status
| Phase | Skill | Status | Artifact | Date |
|---|---|---|---|---|
| 1 | cro-methodology | done (public, qualitative evidence) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 2 | ux-heuristics | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 3 | refactoring-ui | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| 4 | web-typography | done | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | top-design (optional, pass 1) | done | DESIGN.md `## Design Direction` | 2026-12-11 |
| — | obviously-awesome (added) | done | POSITIONING.md | 2026-12-11 |
| 5 | storybrand-messaging | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 6 | high-perf-browser | done (brief: budget only, no field data) | METRICS.md, WEBSITE.md, EXPERIMENTS.md | 2026-12-11 |
| 7 | made-to-stick | done | POSITIONING.md, EXPERIMENTS.md | 2026-12-11 |
| 8 | design-everyday-things | done (home page + hand-off to sign-up only) | DESIGN.md, EXPERIMENTS.md | 2026-12-11 |
| — | steve-jobs-design-review + top-design score (self-review) | done | WEBSITE.md `## Audit Findings` | 2026-12-11 |
Statuses: pending · in-progress · awaiting-evidence · done · deferred: <reason> · skipped: <reason>

## Key Decisions
| Date | Phase | Decision | Rationale |
|---|---|---|---|
| 12-11 | Intake | ONE action = connect your first agent. Button "Connect your first agent" → /sign-up. The `claude mcp add` line stays as the same action's second door, not a second goal. | The founder's own "aha" is "connect one agent you already use… wait for the first question". Sign-up page itself says "Then create a workspace and connect your first agent", so the label matches what happens. |
| 12-11 | 1 | Cut competing CTAs: "See how decisions work", "Star on GitHub", "Connect in one prompt", hero "Get started" vs "Create a workspace" duplication. One Direct + one Transitional ("See a decision", in-page anchor). | cro: "a page with three CTAs has no goal". Seven exits counted on the live page. |
| 12-11 | 1 | Attack the missing link (no proof / no trust counter at the CTA) before the blocked artery (length). Do both in the shipped variant because traffic is low and only bold tests can read. | Low traffic → bold changes reach significance on smaller samples (cro §6). |
| 12-11 | 1 | Accept qualitative + heuristic evidence. | No analytics, no surveys exist publicly. |
| 12-11 | 2 | Fix severity 3s now (CTA sprawl, duplicate sections, category jargon); backlog severity 1-2 (theme switcher, footer depth). Order by severity, not ease. | Skill rule. |
| 12-11 | 3 | Introduce new tokens rather than reuse the live Tailwind set: one dusk hue (9 shades), warm tinted grays, ember as the only accent. | Live site runs 8 accent themes (Dusk/Ledger/Ink/Console × light/dark); a concept page needs one owned system. |
| 12-11 | 3 | Grayscale pass first; ember accent added only to the Direct CTA, the "waiting on you" badge and the chosen option. | refactoring-ui + top-design "accent only on CTAs and single-detail moments". |
| 12-11 | 4 | Repair the pairing: Bricolage Grotesque (display) + Instrument Sans (body); system mono for the command. Drop Inter. Budget < 200 KB fonts. | top-design bans Inter for hero type; web-typography caps at two families. System mono costs nothing. |
| 12-11 | top-design | Signature moment: "the call at the top" — the real boulder artwork full-bleed, with a live decision card on the hill that the visitor can answer (1/2 keys or click), with Undo. | It is the product's core act (making a call) done by the visitor in the first screen. |
| 12-11 | top-design | Rejected: Lenis/Locomotive smooth scroll, custom cursor, pinned scroll scenes. | Brief forbids scroll hijacking and custom cursor; smooth-scroll libraries re-time native scroll. |
| 12-11 | Pos. | Category: subcategory of the familiar "task tracker" — "the task tracker your agents keep" — not the invented "decision center". | Dunford: new category = education tax; visitors already know trackers, and the live page's own "Task management, flipped" argument rests on that frame. |
| 12-11 | Pos. | Best-fit customer: people who already run two or more agents (coding agents and assistants) and lose questions across chat windows. | Launch post: "anyone running more than one agent… two groups feel the pain first". Connect path is MCP/CLI-shaped, so technical early adopters first. |
| 12-11 | 5 | Keep the live headline "AI agents do the tasks. You make the calls." — it already passes the one-hearing test. Rewrite the subhead to name the internal problem (being the clerk / tab-checker). | Clear beats clever; the headline is the strongest asset on the page. |
| 12-11 | 5 | Internal problem the copy must name: "you have become the clerk between your own agents". | Owner's words: "Why are we still the data-entry clerks?" |
| 12-11 | 6 | No field data; ship a budget: ≤ 4 images (all real, already WebP, sized), 2 font families, no JS framework, < 6 KB inline JS. | Brief: keep the page light. |
| 12-11 | 7 | Commander's Intent: "Your agents push the boulder; you only make the call at the top." Sisyphus moves from section 4 to the spine of the page. | Highest SUCCESs score of all candidate messages (see POSITIONING.md). |
| 12-11 | 7 | Human-scale stat: none invented. Use the owner's concrete scenario ("ten agents in ten chat windows… ten places a question can wait unseen") instead of a number. | No published usage numbers. Limits forbid invented ones. |
| 12-11 | 8 | Constraint over warning: the copy button gives feedback in place ("Copied"); the demo decision has Undo rather than a confirm. | Norman: feedback within 0.1 s, undo over "are you sure". |
| 12-11 | Proof | Use only published proof: MIT licence, self-host, founder credentials from the launch post, browser approval/levels/lifetimes/revocation from docs. No testimonials, logos, counts or prices — none are published. | Limits. |

## Next Actions
- [ ] Run EXP-001 (this build vs live control) for one full business cycle once traffic allows (owner: growth, P1)
- [ ] Add an exit question on /sign-up: "What almost stopped you from connecting an agent?" to replace public-evidence objections with real ones (owner: founder, P1)
- [ ] Publish a hosted-price or "free while in beta" statement if true — the Price objection has no published counter (owner: founder, P1)
- [ ] Collect two named early-user quotes with permission before adding any social proof (owner: founder, P2)
