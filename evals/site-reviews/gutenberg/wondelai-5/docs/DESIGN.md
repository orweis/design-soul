# Design System

## Design Direction
(top-design, concept before code)
- Brand essence: **open** (free, open shelves, open since 1971).
- Visual tension: 1971 teletype capitals vs. finely set book type; monumental number vs. small, quiet reading text.
- Signature moment: the "1971" band — the first line of the Declaration of Independence in uppercase mono, as Michael Hart typed it (FAQ), a blinking caret, then the same words re-set in Newsreader italic lower case, with a link to eBook #1. Screenshot-worthy, true, only-Gutenberg.
- Technical ambition: deliberately low. One serif variable family, CSS-only typing reveal, no scroll library (brief forbids scroll hijacking; top-design's Lenis advice ignored).
- Colour: warm paper and ink, one teal accent taken from the current header (continuity), the logo's gold for numerals only.

## Typography
- Display + text: Newsreader (variable, optical size 6–72), weights 400–600 + italic. UI labels: same family; numerals lining.
- Signature only: IBM Plex Mono 500.
- Scale (px): 13 / 15 / 17 / 20 / 24 / 32 / 44 / 64 / 104 (hero, desktop) — clamp() fluid.
- Body 18px desktop / 17px phone, line-height 1.6, measure ≤ 62ch. Headings 1.02–1.15.
- Loading: Google Fonts css2 with display=swap, preconnect; two families; latin subset by default.

## Tokens
- Spacing: 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96 / 128.
- Paper #f5f0e6, paper-2 #ece4d4, ink #1c1915, ink-2 #4a443b (7.9:1 on paper), ink-3 #6b6357 (5.2:1), rule rgba(28,25,21,.14).
- Accent teal #1d5d6c (7.0:1 on paper, white text 7.4:1); teal-50 #e3eef0. Gold #8a6a1f for numerals (4.9:1).
- Night (signature band): #15130f with paper text.
- Shadows: cover sm `0 1px 2px rgba(28,25,21,.18), 0 6px 14px -6px rgba(28,25,21,.35)`.
- Radius: 2px (books are square), 999px for chips.

## Components
| Component | Decision | Status |
|---|---|---|
| Header | Real PG logo in its own pale-blue plate; 5 nav links; Donate as outlined secondary | built |
| Hero search | Label visible, 64px field, filled teal button "Find a book", chips | built |
| Plan | 3 numbered steps, no icons | built |
| Shelf | Real covers with width/height, titles not truncated | built |
| Index | 9 categories as a two-column typographic index | built |
| 1971 band | Mono → serif re-set | built |
| Help band | Volunteer + donate, plain text, two text links | built |

## UX Audit Findings
| Issue | Heuristic | Severity | Fix | Status |
|---|---|---|---|---|
| Outage apology is the first thing read | 8 Minimalist / Krug "happy talk" | 3 | one-line status | done |
| No visible search on phone | 6 Recognition over recall / Trunk test "where's search" | 3 | full field in hero | done |
| Ten equal boxes, nothing primary | 8 Minimalist | 3 | one hero, then a reading order | done |
| "find more" ×2 ambiguous | 2 Match real world | 2 | "All most-read books →" | done |
| Truncated titles "Frankenstei n; or, The modern …" | 4 Consistency / legibility | 2 | full title, 2-line clamp only at small width | done |
| Two "Our Social Media"/"Feeds" boxes identical | 4 Consistency | 1 | one footer line | done |
| Gulf of execution: "will it work on my Kindle?" | Norman, execution | 3 | step 2 names Kindle, Kobo, phone, browser | done |
| Gulf of evaluation: empty search | Norman, constraints | 2 | `required` + chips | done |
| Focus states default | 7 / a11y | 2 | 3px teal outline + offset | done |

## Microinteraction Inventory
- Cover hover: lift 4px, custom ease cubic-bezier(.16,1,.3,1). Reduced motion: none.
- Caret blink in 1971 band; hidden under reduced motion.
- ::selection in teal-50.
