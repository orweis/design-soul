# Design System

## Design Direction
top-design concept:
- BRAND ESSENCE: *redrawable*.
- VISUAL TENSION: engineering precision (mono labels, wires, grid) vs. the ease of a sketch (one hand-placed accent, big soft display type).
- SIGNATURE MOMENT: the hero flow editor. Three chips under the diagram ("+ Passkeys", "+ Enterprise SSO", "+ AI agent consent"). Pressing one splices a node into the flow with a drawn wire; a counter beside it, "Your app code: 0 lines changed", never moves. Reset always visible. Illustration drawn in code, labelled as an illustration.
- TECHNICAL AMBITION: SVG wires that draw themselves (stroke-dashoffset), no library, reduced-motion = instant.
- Light paper page (#F6F7F4) so the real logo file (ink on light) is used untouched. One dark ink band for customer marks (their white files used untouched).
- Accent: the logo's own gradient (#0081B3 -> #00FFFF -> #6FEF2D), used only on wires, the CTA underline and focus rings. Primary button = ink #0A101A, not cyan (cyan on light fails contrast).

## Typography
- Display: Bricolage Grotesque 600/700 (opsz axis), -0.035em tracking, H1 clamp(48px, 7.2vw, 112px), line-height 0.95.
- Text: IBM Plex Sans 400/500, body 18px / 1.6, measure max 62ch.
- Labels/nodes: IBM Plex Mono 500, 12-13px, uppercase eyebrow +0.08em.
- Scale: 13 / 15 / 18 / 22 / 30 / 44 / 64 / 112 (display:body ~6:1 desktop; top-design asks 10:1, rejected for legibility of a long H1).
- Loading: Google Fonts with display=swap, preconnect, latin subset only, 5 files.

## Tokens
- Spacing: 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96 / 144.
- Ink: #0A101A (logo ink), 800 #1C2430, 600 #46505E, 400 #7A8494, 200 #D9DDD6, 100 #ECEEE8, paper #F6F7F4, card #FFFFFF-ish #FCFCFA.
- Brand: deep #0081B3, cyan #00D9E8 (darkened from #00FFFF for strokes), lime #6FEF2D.
- Shadows: sm 0 1px 2px rgba(10,16,26,.06); md 0 1px 2px rgba(10,16,26,.06), 0 12px 32px -12px rgba(10,16,26,.18).
- Radius: 6 (chips), 12 (cards), 20 (canvas).

## Components
| Component | Decision | Status |
|---|---|---|
| Nav | Logo, 4 links (Product, Docs, Customers, Pricing), Log in, Talk to sales (text), Start free (filled ink) | built |
| Hero | Left-aligned headline over 7 cols; flow canvas bleeds right; CTA row + price microcopy | built |
| Flow editor | SVG nodes + chips (aria-pressed toggles), counter, reset | built |
| Logo band | Ink band, 10 real white logos, height-normalised | built |
| Plan | 3 numbered steps, horizontal on desktop | built |
| Proof | One giant pull quote + 2 small quotes, links to case studies | built |
| Identities | 4-row list with mono index | built |
| Build ways | 3 columns, each with the live site's own first-person line | built |
| Close | Stakes line, CTA, G2 badges | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Hero asks visitor to parse IAM/agentic/MCP/360° | Match real world (2); Don't make me think | 4 | Plain words: login, SSO, AI agents | done |
| Two filled CTAs in nav + two in hero | Aesthetic & minimalist (8) | 3 | One filled CTA everywhere | done |
| Testimonials and auth methods hidden in carousels, arrows only | Recognition over recall (6); visibility | 3 | Static, all visible | done |
| Mega-menus on 6 of 7 nav items (hover) | Flexibility; works without hover | 2 | Concept: 4 plain links | done |
| No search on the site header | Trunk test: where's search? | 2 | Docs link; site search backlog | backlog |
| Floating chat widget covers CTA area on mobile (before-mobile-fold) | Aesthetic/minimalist; error prevention | 2 | Owner: delay widget until scroll > 50% | backlog |
| Gulf of execution: "Video overview" unclear what happens (modal? new page?) | Norman: signifiers | 2 | Cut; transitional link says where it goes ("quick start", docs) | done |
| Flow editor: invalid states | Norman: constraints | - | Chips are toggles; nodes can only be added in valid positions; Reset | done |
| Feedback on chip press | Norman: feedback < 0.1s | - | Node + wire appear immediately; aria-live announces "Passkeys step added. App code: 0 lines changed." | done |
Trunk Test (home): site = yes (logo), page = yes, sections = yes, options = yes, you-are-here = n/a on home, search = no (logged).

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Chip toggle | click/Enter -> splice node -> wire draws 500ms expo-out -> counter pulses but stays 0 | reduced-motion: no draw | built |
| Button hover | ink -> deep teal underline sweep | custom easing | built |
| Focus | 2px cyan-deep ring offset 3px | | built |
| ::selection | lime | | built |
