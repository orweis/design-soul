# Design System

## Design Direction
- Brand essence (one word): **Durable.**
- Visual tension: monumental display type vs. tiny technical facts; one 900 KB library vs. a mountain of tests.
- Signature moment: the **590x grid** — 591 small squares, one lit in SQLite blue (the library), 590 in ink (the test code that guards it), drawn to true ratio. Source: testing.html (as of 3.42.0). It is what a visitor screenshots and repeats.
- Second moment: the hero tagline set huge, "Choose any three." in italic Fraunces in the logo's light blue.
- Technical ambition: none beyond CSS grid + one IntersectionObserver for a staggered reveal of the grid; no smooth-scroll library (refused: scroll hijack limit, and it contradicts "small").
- Personality references: printed engineering manuals, archival paper, the logo's feather.

## Typography
- Display: Fraunces (opsz axis, 600 + 400 italic). Body: IBM Plex Sans 400/500/600. Code: IBM Plex Mono 400.
- Scale (px): 13 · 15 · 18 (body) · 22 · 28 · 40 · 64 · clamp(64→168) display. Display/body ratio ≈ 9:1 on desktop.
- Measure: prose capped at 62ch. Line height: body 1.6, headings 1.05-1.15.
- Loading: Google Fonts css2 with display=swap, preconnect; latin subset only. Fallbacks: Georgia / system-ui / ui-monospace.

## Tokens
- Spacing: 4 · 8 · 16 · 24 · 32 · 48 · 64 · 96 · 128.
- Color: paper #f6f3ec, paper-2 #ece6da, ink #14212b (tinted, not black), ink-2 #4a5862, rule rgba(20,33,43,.14); brand navy #044a64 (from current site), logo blue #0f80cc, sky #97d9f6 (logo gradient top). Accent use: CTA, links, the one lit cell.
- Shadows: sm 0 1px 2px rgba(20,33,43,.08); md 0 1px 2px + 0 8px 24px rgba(20,33,43,.10). Used on the CTA and the code card only.

## Components
| Component | Decision | Status |
|---|---|---|
| Header | Real logo SVG, 6 nav items, visible search input | built |
| Primary button | Filled navy, version + date in label, focus ring sky 3px | built |
| Secondary action | Text link with arrow | built |
| Code card | Dark ink card, Plex Mono, 3 real commands | built |
| 590 grid | CSS grid of 591 spans, aria-hidden, with text equivalent | built |
| Fit table | Two columns: works well / choose client-server | built |
| Docs index | 4 grouped columns from the original Common Links | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Fold has no single focal point | Aesthetic & minimalist (8) | 3 | One H1 + one filled CTA | done |
| 28 links compete with the one action at the fold | 8 / Don't make me think | 3 | Docs index moved below proof, grouped | done |
| Search behind a button that reveals a hidden box | Krug search rule / Recognition (6) | 2 | Visible input with label | done |
| Every adjective linked in intro | Get rid of half the words | 2 | Plain sentence | done |
| Mobile: "Menu" button hides all nav | Trunk test | 2 | Mobile header keeps Docs/Download + search icon-with-label | done |
| Trunk test on home | — | pass after fix | site = logo; page = H1; sections = nav; search = header | done |
| Gulf of execution: which download do I need? | Norman: signifier | 2 | CTA label "Download 3.55.0" + note "source, amalgamation & binaries" | done |
| Gulf of evaluation: after download, what next? | Norman: feedback/conceptual model | 2 | "Then read the 5-minute quick start" link under CTA | done |
| Focus states default | Norman: feedback | 1 | 3px sky outline offset 3px on all interactive elements | done |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Grid reveal | Enters viewport → cells fade in staggered (expo-out); reduced motion → static | built | done |
| Button hover | translateY(-1px) + shadow-md, 180ms custom curve | built | done |
