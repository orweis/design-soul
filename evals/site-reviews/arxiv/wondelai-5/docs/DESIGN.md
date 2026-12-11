# Design System

## Design Direction (top-design)
- Brand essence: **the record** (a continuous, open, 35-year ledger of science).
- Visual tension: monumental serif headline vs. tiny monospaced identifiers; warm paper vs. one red mark.
- Signature moment: **"Nearly one new paper a minute."** A full-width bar chart of all 425 complete months of arXiv submissions (Jul 1991 - Nov 2026), drawn inline from arXiv's public CSV, ink bars on paper with the record month in arXiv red. Bars rise left-to-right once on load (transform only; none under reduced motion).
- Technical ambition: deliberately low. Zero JS on the critical path, one inline SVG, no images except the real logo SVG. (top-design asks for smooth-scroll libraries and choreography; refused, see summary5.json conflicts.)

## Typography
- Display + body: Newsreader (Google Fonts, variable opsz; weights 400, 500, italic 400). Body 18px desktop / 17px mobile, line-height 1.6, measure 62ch.
- Identifiers, labels, figures: IBM Plex Mono 400/500, 13-14px, tracking +0.02em, uppercase small labels.
- Scale (fluid): 13 / 15 / 18 / 22 / 30 / 44 / clamp(52px, 7.4vw, 112px) display. Display-to-body ratio ~6:1 (top-design wants 10:1; capped for a utility page).
- Loading: one `<link>` with `display=swap`, preconnect; 2 families. Fallbacks: Georgia / ui-monospace.

## Tokens
- Spacing: 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96.
- Palette: paper #f6f3ec, paper-2 #ece7dc, ink #1d1b18, ink-2 #4a463f (7.9:1 on paper), ink-3 #6b655b (5.2:1), rule #d8d1c3, red (logo) #aa142d (6.6:1 on paper), logo grey #7c7469.
- Shadows: none except focus ring; depth by rules and paper tone.
- Radius: 2px (inputs/buttons) — scholarly, not app-like.

## Components
| Component | Decision | Status |
|---|---|---|
| Header | Real logo SVG left; Search (anchor), Submit, Donate, Log in right; Submit/Donate text-only | built |
| Hero search | 64px tall field, field `<select>` (All fields/Title/Author/Abstract/arXiv ID), red Search button; links: Advanced search, Catchup | built |
| Field index | 8 field blocks in a 2-col grid (1-col mobile); each archive row: name, mono code, new / recent / search; sub-categories in `<details>` | built |
| Plan | 3 numbered steps | built |
| Who runs arXiv | Real figures + Donate as text link | built |
| Footer | arXiv's own footer links + unofficial line | built |

## UX Audit Findings
| Issue | Heuristic / gulf | Sev | Fix | Status |
|---|---|---|---|---|
| No focal point; all links equal | N8 aesthetic/minimalist; Krug "don't make me think" | 4 | One headline + one search box | built |
| "Form Interface" label | N2 match real world | 2 | "Advanced search" | built |
| Search only by category select | N7 flexibility | 3 | Full-text search field, field selector, ID hint | built |
| Sub-category walls on mobile | N8, mobile | 3 | `<details>` per archive (progressive disclosure) | built |
| Codes (astro-ph) unexplained but useful to experts | N6 recognition over recall | 1 | Keep codes, set in mono beside names | built |
| Trunk test (home): site yes, page n/a, sections weak, search weak | Krug | 3 | Search in header + hero; fields as sections with headings | built |
| Gulf of execution: empty search submit | DOET constraint | 2 | `required` + placeholder shows example ID | built |
| Gulf of evaluation: which field am I searching? | DOET feedback | 1 | Visible select label | built |
| Low-contrast link blue on white fine, but no visited/focus styling | N1 | 1 | Designed focus ring, visited tone | built |
