# Website

> Evidence note: everything here is **public and qualitative** — the live page, its docs, llms.txt, the sign-up page and the founder's launch post. There is no analytics, no heatmap, no survey and no visitor research. GitHub issues could not be read from this session. Treat every finding as a hypothesis for EXPERIMENTS.md, not a measured fact.

## Sitemap
`/` (this concept) → `/sign-up` (Direct CTA) · `/docs` · `/docs/getting-started` · `/docs/quick-connect` · `/docs/security` · `/docs/self-hosting` · `/docs/agents` · `/blog/introducing-phean` · GitHub `orweis/phean` · `/sign-in`

## Page Briefs
### / (home)
- Purpose & primary conversion action: connect your first agent (→ /sign-up; Claude Code users: copy the `claude mcp add` line).
- Message (from POSITIONING.md): AI agents do the tasks. You make the calls. Phean is the task tracker your agents keep, with one page where every question they have for you waits.
- CTA (direct + transitional): Direct "Connect your first agent". Transitional "See a decision" (in-page anchor to the Decisions view).
- Copy blocks (shipped order): 1 Hero + live decision (signature) · 2 Problem: ten windows / you the clerk (before → after) · 3 Plan: three steps, Sisyphus as the spine · 4 One page to ask on (Decisions view) · 5 Works with the agents you run · 6 You stay in charge (trust) · 7 Who built it (guide authority) · 8 Stakes + final CTA · footer.

## Conversion Elements
| Objection (Big 5) | Counter | Placement | Status |
|---|---|---|---|
| Trust — "Am I handing my email and repos to another service?" | Phean has no connectors of its own; each agent is approved in your browser with a level (Read/Write/Admin) and a lifetime; revoking cuts it off on its next request; workspaces are isolated. | Directly under the hero CTA (one line) and section 6. | shipped |
| Trust — "Who is behind this? Will it last?" | MIT-licensed, self-hostable (one Next.js app + Postgres). Built by Or Weis (co-founder/CEO Permit.io, previously Rookout) — from the launch post. | Hero proof line; section 7. | shipped |
| Price — "What does it cost?" | **No published hosted price.** Only counter available: open source, self-host. Gap logged. | Section 7. | partial — owner action |
| Fit — "Does it work with my agent?" | Names: Claude Code, Cursor, VS Code, Codex, Claude apps, ChatGPT and Dots, Grok, Muse, Instinct, your own bot; anything that speaks MCP. | Section 5, next to the plan. | shipped |
| Timing — "I only run one agent today." | CO only: the second agent is where questions start to get lost; the ledger is there before then. | Section 2 copy. | shipped (soft) |
| Effort — "Setup sounds like work." | One command or one prompt ("Connect to Phean.ai"); approve in the browser; no key to copy. | Hero, plan step 1. | shipped |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| Seven competing exits above and around the fold (Get started, Create a workspace, See how decisions work, Copy, GitHub, Read the docs, Connect in one prompt) | 3 | One Direct + one Transitional; command kept as the same action | fixed in build |
| Category word "decision center" is invented; 5-second reader must decode it | 3 | Anchor in familiar frame: "the task tracker your agents keep" | fixed in build |
| Page explains the same idea 3-4 times (Decisions inbox, "fleet needs one place", personal-assistants section, use-case tab 1 all show flight/dinner/gift questions) | 3 | Merge into one Decisions section; cut use-case tabs, handoff theatre, timetable | fixed in build |
| No proof at the CTA; trust facts (browser approval, revocation, MIT, founder) sit in features grid, footer and blog | 3 | One proof line under CTA, trust section before the final CTA | fixed in build |
| Sisyphus story — the most memorable idea — sits in section 4 after a logo strip | 2 | Make it the spine: hero art, plan steps, closing line | fixed in build |
| Mobile: hero art falls below the fold; command truncates to "htt…" | 2 | Art cropped behind headline on mobile; command wraps in a scrollable code line | fixed in build |
| No hosted price or "free" statement anywhere visible | 2 | Owner to publish; not invented here | logged |
| Theme switcher (4 themes × 3 modes) in footer | 1 | Removed from concept | fixed in build |
| Phase 6: no CWV field data available; live page ships 640 KB HTML | 2 | Concept budget: static HTML, 4 sized WebP images, 2 font families, inline JS < 6 KB | fixed in build |
| Self-review (steve-jobs + top-design), first capture: see bottom | — | — | see below |

### Self-review log
- Pass 1 score and fix recorded after first capture (see summary5.json `self_review`).

## Lead Capture
Not used. A quiz or scorecard would compete with the ONE action.
