# Design System

## Design Direction
- Brand essence: **unmistakable** (Ling's loud, personal brand).
- Visual tension: loud brand, quiet numbers. Carnival paisley vs. a calm, printed price sheet.
- Signature moment: **the Price Tag** — a framed paisley stage holding one real deal; the monthly price in huge yellow numerals; the car (owner's transparent cut-out) breaks out of the frame; a perforated paper stub lists every term (initial payment, months, miles, VAT, in stock). Loads with a short choreographed reveal (price rises, car drives in), off under reduced motion.
- Technical ambition: deliberately low. One page, no framework, ~10 KB of script.
- top-design rules not followed: smooth-scroll library (brief forbids scroll hijacking; perf), custom cursor (brief forbids), 10:1 display:body scale only in the price, not the H1 (readability of a sales page wins).

## Typography
- Display: Bricolage Grotesque 700/800 (headings, price numerals, tabular figures on). Body/UI: Figtree 400/600/700.
- Scale (px): 13 · 15 · 17 (body) · 20 · 24 · 32 · 44 · 60 (H1 desktop, clamp 40-64) · price 120-200 (clamp).
- Measure 60-66ch on prose; line-height 1.6 body, 1.05-1.15 display; text-wrap: balance on headings.
- Loading: Google Fonts css2 with display=swap, preconnect, latin subset via unicode-range; 5 weights ≈ 120-150 KB woff2.

## Tokens
- Spacing: 4 · 8 · 16 · 24 · 32 · 48 · 64 · 96.
- Colour: ink #121433 (from the paisley's deep blue), ink-2 #3b3f63, ink-3 #6b6f8e; paper #fbf8f1; card #ffffff; line #e7e2d6; magenta (action only) #c4157c / hover #a50f67 / tint #fde7f3; yellow (price on dark only) #ffd23f; blue (links on paper) #2338d6.
- Shadows: sm 0 1px 2px rgba(18,20,51,.06), 0 1px 1px rgba(18,20,51,.04); lg 0 18px 40px -12px rgba(18,20,51,.25).
- Radii: 10 (inputs, buttons), 18 (cards, stage).

## Components
| Component | Decision | Status |
|---|---|---|
| Header | Logo (owner's file) left, 5 links, phone + WhatsApp right | built |
| Finder | Car/Van and Personal/Business segmented switches, Make + Budget selects, one magenta button | built |
| Price Tag | Paisley stage, yellow price, car breaks frame, perforated stub | built |
| Proof strip | 5 items, badges at real aspect ratio | built |
| Deal card | Photo, make/model, spec, big monthly, terms row, "In stock" only when true | built |
| Filters | Owner's three tile artworks (Special offers = all, Electric, In stock) as toggle buttons, live count, empty state | built |
| Plan | 3 numbered steps | built |
| Real people block | Owner's cartoon art, owner's words, contact list | built |
| FAQ | 5 native details/summary | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| No headline; can't tell what the site is in 5 s | Trunk test / Krug "what site is this" | 3 | H1 + eyebrow with place and year | built |
| Carousel rotates deals out of view; terms are pixels | Visibility of status; recognition over recall | 3 | Static featured deal in text | built |
| Finder defaults "All makes / All models / All body styles / Any budget" with no label | Match real world; Don't make me think | 2 | Visible labels, 2 selects not 4 | built |
| "I want a car / I want a van" tabs + "Personal/Business" toggle styled differently | Consistency | 2 | Same segmented control for both | built |
| Every card says "Special offer" | Aesthetic/minimalist | 2 | Removed | built |
| Broken Feefo image at fold | Error prevention / trust | 2 | Real badge, fixed size | built |
| Blue (#0000ff-ish) body paragraphs, low line length control | Contrast/readability | 1 | Ink text, 62ch | built |
| Finder submit: gulf of evaluation (what happens next?) | Norman — feedback | 2 | Button shows count: "Find my deal" → inline status "Showing 12 deals" + scroll to grid | built (concept) |
| Make × budget can produce zero results | Norman — constraints | 2 | Budget bands; zero state offers nearest deals + "Ask a person" | built (concept) |
| Chips: filter state not announced | Norman — feedback | 1 | aria-pressed + live count | built |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Hero reveal | load / price rises, car drives in / once | 900 ms, cubic-bezier(.16,1,.3,1); off for reduced motion | built |
| Card hover | pointer / lift 4px + shadow-lg | transform only | built |
| Chip filter | click / cards hide, count updates | aria-live | built |
