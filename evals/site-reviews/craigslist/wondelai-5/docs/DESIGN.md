# Design System

## Design Direction (top-design)
- Brand essence: **neighbourly** (plain, local, unglamorous on purpose).
- Visual tension: a monumental serif sentence against a dense, tiny-typed index of 150+ links — "a poster pinned on a bulletin board".
- Signature moment: the search *is* the headline. "I'm looking for ___ in ___" set at ~110px; the blank is a real input whose italic purple placeholder cycles through real category examples (a couch, a room to rent, a used bike, free firewood, a weekend gig).
- Technical ambition: deliberately low. No library, one small inline script, two font families.
- Colour: warm paper, tinted ink, craigslist's own peace-sign purple as the single action colour, classic link blue for the index (heritage signifier: blue = link).

## Typography
- Display: Instrument Serif 400 / italic (nods to the Times wordmark). Clamp 44px to 116px, tracking -0.02em, line height 1.0.
- UI/body: Instrument Sans 400/600. Body 17-18px, line height 1.55, measure < 60ch. Index links 15.5px / 1.45 (scan, not read).
- Scale: 13 · 15.5 · 18 · 22 · 30 · 44 · 116 (display:body ~ 6.5:1; top-design wants 10:1 — not reached on purpose, see skill notes).
- Loading: Google Fonts, display=swap, 3 files; fallbacks Georgia / system sans.

## Tokens
- Spacing: 4 · 8 · 16 · 24 · 32 · 48 · 64 · 96.
- Palette: paper #f6f3ea, paper-2 #eeeadc, ink #1c1a26, ink-2 #4a4757, ink-3 #6f6b7c (only large/meta), rule #d9d3c2, purple 50 #f3e9f3 · 500 #7a1f7a · 700 #5c135c, link #2323b8 (visited #5c135c).
- Shadows: none, rules only (bulletin board, not cards).
- Radius: 2px on inputs/buttons; 999px on area chips.

## Components
| Component | Decision | Status |
|---|---|---|
| Sentence search | input inherits display type; button = purple filled, 64px tall | built |
| Area select | real select, styled as underlined serif word | built |
| Quick picks | text links with counts removed (no counts are published) | built |
| Index group | serif head + 2-col sans list, rules between groups | built |
| Post an ad | outline button in header, repeated in safety section | built |
| Events week | 7 date links built from today | built |

## UX Audit Findings
| Issue | Heuristic | Severity | Fix | Status |
|---|---|---|---|---|
| No single primary action | 8 Aesthetic/minimalist; Krug "don't make me think" | 3 | sentence search | built |
| Search not where expected / tiny | Quick diagnostic "can I find search" | 3 | search is hero | built |
| Mobile tab rail hides 6 of 7 groups | 6 Recognition over recall | 3 | stacked groups | built |
| Emoji icons render differently per platform | 4 Consistency | 2 | removed | built |
| Abbreviations sfc/sby/eby/pen/nby/scz unexplained | 2 Match real world | 2 | code + full name | built |
| "faves", "acct" abbreviations | 2 Match real world | 1 | "favorites", "account" | built |
| Trunk test (home): site yes, page yes, sections yes, search weak | Trunk test | — | search fixed | built |
| Gulf of execution: blank field with no example | Norman signifier | 2 | cycling example placeholder + label | built |
| Gulf of evaluation: area choice silently applied | Norman feedback | 1 | selected area stays visible in the sentence | built |
| Error: empty query | Norman constraint | 1 | empty search goes to all listings in area, no error state | built |
