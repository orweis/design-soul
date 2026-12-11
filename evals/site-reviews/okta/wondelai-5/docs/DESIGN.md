# Design System

## Design Direction (top-design)
- Brand essence: **custody** - every identity is in someone's hands.
- Visual tension: warm paper and ink vs one cold electric blue; monumental serif vs a small, exact ledger.
- Signature moment: **the register.** In the hero, people and agents sit on one list in the same row format. One agent has no owner and is flagged. A real switch revokes it: the row strikes through, status text announces "Access revoked. Logged to audit trail." Press again to restore (undo). Drawn in code, labelled "Illustration", so it cannot pass for a product screenshot.
- Technical ambition: none beyond craft. Load choreography with custom easing, disabled under prefers-reduced-motion. No scroll hijack, no custom cursor (top-design wants smooth scroll; the brief forbids it).
- Before score (top-design rubric, current okta.com home): Type 5, Composition 5, Motion 5, Color 4 (the purple-blue "AI gradient" the skill names as a mistake), Details 6 -> 5.0.

## Typography
- Display: Instrument Serif 400 (+ italic), Google Fonts. Text: IBM Plex Sans 400/500/600. Labels: system ui-monospace (no download).
- Scale (fluid clamp): body 18px, small 15px, label 12-13px mono uppercase, h3 24px, h2 clamp(40-72px), H1 clamp(48px-112px). Display/body = 112/18 ~ 6:1 desktop; the 10:1 rule is relaxed for a selling page (see conflicts).
- Measure: 60ch max on paragraphs. Line height: body 1.6, headings 0.98-1.1. Tracking -0.02em on display.
- Loading: one Google Fonts link, display=swap, preconnect. Estimated < 150 KB woff2.

## Tokens
- Spacing: 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96 / 128.
- Colour: ink #101218 (tinted), ink-2 #1b1e27, paper #f5f3ee, paper-2 #ebe8e0, text-2 #4a4d57 (7.9:1 on paper), line rgba(16,18,24,.12), accent Okta-blue #1f3bff (used only on the primary button, the switch, focus ring), signal #e2482b (only on the unowned-agent flag).
- Shadows: two-part, used only on the register card and primary button hover.
- Radius: 6px controls, 14px cards.

## Components
| Component | Decision | Status |
|---|---|---|
| Header | Logo (Okta's own white SVG on ink), 4 nav labels, Log in, Free trial text, one filled "Talk to an expert" | built |
| Hero | Static, left text / right register, one button + one text link | built |
| Register | Rows: avatar glyph (initial or agent mark), name, type, owner, scope, status; one switch | built |
| Logo strip | Okta's published customer logos, greyscale to one ink tone | built |
| Four questions | Okta's own blueprint questions as large serif numerals | built |
| Quotes | Two published customer quotes, name and title as Okta prints them | built |
| Carousel, article tabs, masterclass bar | cut | cut |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Auto-rotating hero carousel hides 2 of 3 messages and moves while reading | Visibility / user control | 4 | Static hero | fixed |
| Two equal-weight hero buttons + header CTA | Aesthetic & minimalist (one primary) | 3 | One filled button | fixed |
| "Dive deeper" label says nothing about destination | Match real world | 3 | "Talk to an expert" / "Take the 8-question readiness check" | fixed |
| Mega-nav of 6 menus, ~90 links | Recognition over recall; too many choices | 2 | 4 top labels in concept; full IA backlog | partial |
| Product route cards are dark-on-dark with only an arrow at the bottom | Signifiers | 2 | Text link with verb + noun | fixed |
| Trunk test: site, page, sections, search all present on before page | - | pass | keep search in real build | noted |
| Gulf of execution: the register switch must look pressable | Norman: signifier | 2 | Real button role="switch", label, focus ring, state text | fixed |
| Gulf of evaluation: switching must show what happened | Norman: feedback | 2 | Row strikes, status line updates within 0.1 s, aria-live | fixed |
| Error forgiveness | Norman: undo | 1 | Second press restores | fixed |
| Contact form, trial form | Norman: constraints | n/a | not in scope (off-page); trial form has 120+ item country list - backlog: default by geo | backlog |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Register switch | click/Enter/Space -> revoke -> row struck, status text, aria-live -> press again restores | as described | built |
| Load reveal | on load, hero lines rise 12px with expo-out stagger; none under reduced motion | built |
