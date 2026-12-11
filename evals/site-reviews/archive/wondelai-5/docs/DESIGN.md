# Design System

## Design Direction
- Brand essence: *keeping*. Visual tension: monumental serif vs a thin, precise ruler; ink-dark hall vs paper reading rooms.
- Signature moment: the hero search sits on a 30-tick ruler from 1996 to today (one tick per year, red marker on "today"); the field is the time machine. Ticks draw in once on load (custom easing), static under reduced motion.
- Motion: load choreography (H1 lines rise 120 ms apart, ruler ticks stagger), shelf hover lift. No smooth-scroll lib, no cursor.

## Typography
- Instrument Serif 400 (+italic) for display; Instrument Sans 400/500/600 for text. Google Fonts, display=swap, preconnect.
- Scale (px): 13, 15, 17, 20, 24, 32, 44, 64, clamp hero 56→128. Display:body ≈ 7.5:1 desktop.
- Body 17px / 1.6, measure max 62ch; headings 1.0-1.1, tracking -0.02em on display.

## Tokens
- Spacing: 4, 8, 16, 24, 32, 48, 64, 96, 128.
- Colour: ink #1c1915 (hall), ink-2 #2a2621, paper #f3eee4, paper-2 #e9e2d4, text #1c1915 / 66% / 48%, rule rgba(28,25,21,.14), accent "archive red" #b8322a (used on: today marker, primary button, focus ring only).
- Shadows: none on paper; one sm shadow on the search field.

## Components
| Component | Decision | Status |
|---|---|---|
| Header | Real logo SVG (icon + wordmark) white on ink; 6 media links; Donate, Log in | built |
| Search | One field, 64px tall desktop, URL detection, Search button red | built |
| Ruler | 31 ticks 1996-2026, decade labels, today marker | built |
| Shelf | 6 spines: big serif number, noun, link | built |
| Plan | 3 numbered steps | built |
| Donate band | statement + button, no amounts pre-picked | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Two search boxes, user must pick the system | Recognition over recall / Consistency | 4 | One box, URL auto-routed | built |
| Number icons without nouns (1T, 298K) | Match real world / mystery meat | 3 | Number + label | built |
| Banner above everything, "Please don't scroll past this" | Aesthetic & minimalist; user control | 3 | Section + header link | built |
| 14 nav items in 2 bars | Aesthetic & minimalist | 2 | One bar | built |
| Fixed ToS bar covers content | Aesthetic | 1 | Static footer | built |
| Gulf of execution: how do I look up an old page? | Norman: execution | 3 | Placeholder + example chips "geocities.com", hint "Paste a web address to go back in time" | built |
| Gulf of evaluation: did it understand my URL? | Norman: evaluation | 2 | Live hint under field switches to "Opens the Wayback Machine" when input looks like a URL; button label stays "Search" | built |
| Empty submit | Norman: constraint | 2 | Empty submit focuses field and shows "Type a title, topic or web address" (no error) | built |
| Trunk test (home) | Krug | - | Site: logo; page: H1; sections: nav; search: hero + header link | pass |
