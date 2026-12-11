# Design System

## Design Direction
Brand essence: **plain**. Visual tension: newspaper density vs one monumental line of type. Signature moment: the rail headline **"Points ÷ time."** over a scatter of the real 30 stories (x = hours since posted, y = points, size = comments); hovering a row lights its dot, hovering a dot tints its row, every dot opens that discussion. Technical ambition: none on purpose — static HTML, ~100 lines of CSS that matter, 20 lines of JS.
top-design rules refused: smooth-scroll library, viewport-filling hero, staggered list reveal, "never system fonts" in fallbacks. Kept: custom easing, branded selection and focus, one owned accent.

## Typography
IBM Plex Sans 400/500/600 (titles, UI) + IBM Plex Mono 400/500 (ranks, points, domains, counts). Titles 16.5px/1.3 desktop and phone; meta 12.5-13px/1.35; display 68px/0.92, -0.045em (60px phone). Scale contrast display:body ≈ 4:1 (top-design wants 10:1 — refused, density wins). Loading: Google Fonts css2 with display=swap and preconnect; Verdana fallback keeps HN's old metrics. Measure: titles are single lines, rail prose ≤ 42ch.

## Tokens
Spacing: 4/8/12/16/24/32/48/72. Light: bg #f6f6ef, raise #fbfbf6, ink #1c1b17, ink-2 #4d4b43 (8.0:1), ink-3 #6b685d (5.1:1), line #e2e0d3, orange #ff6600 (bar, dots, focus only — 2.7:1 so never text), orange-ink #a84300 (5.6:1) for orange text, tint #fdf1e6. Dark: bg #16150f, ink #ecebe4, ink-2 #b9b6aa (9:1), ink-3 #908d81 (5.5:1), orange #ff7a1f, orange-ink #ff9a52 (8.7:1). Radius: 6 (inputs), pill 18, figure 12. No shadows. Easing cubic-bezier(0.16,1,0.3,1).

## Components
| Component | Decision | Status |
|---|---|---|
| Top bar | HN orange, real y18.svg logo, nav with current tab, header search, login | built |
| Story row | rank · vote · title + domain / meta · comments pill (the one filled control) | built |
| Job row | no vote, no pill, greyer title, "job post from a YC company" — as HN does | built |
| Ranking rail | sticky on desktop, after the list on phone/tablet | built |
| More stories | 48px button; snapshot stamp beside it | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Meta text fails contrast | Nielsen 8 / WCAG 1.4.3 | 3 | ink-2 tokens | built |
| Tap targets < 44px | Krug: tiny tap targets | 3 | 44-52px on phone | built |
| Search only in footer | Trunk Test: where's search | 3 | header search | built |
| No current-section marker | Trunk Test: what page | 2 | "top" tab current | built |
| Ranking is invisible to newcomers | Nielsen 1 visibility / Norman conceptual model | 2 | rail | built |
| Vote gives a 1-glyph change as feedback | Norman: gulf of evaluation | 2 | filled orange arrow, +1 point, inline "unvote" | built |
| Vote sits flush against title (slip) | Norman: slips / mapping | 2 | own 32-44px cell, separated by rank column | built |
| No dark mode | Nielsen 7 flexibility | 2 | prefers-color-scheme | built |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Vote | click → aria-pressed, arrow fills, points +1, "unvote" appears; unvote restores and returns focus | concept only, not sent | built |
| Row ↔ dot | hover/focus row lights dot; hover/focus dot tints row | — | built |
| Dot entrance | dots settle once in rank order, 22ms stagger; off under reduced motion | — | built |
