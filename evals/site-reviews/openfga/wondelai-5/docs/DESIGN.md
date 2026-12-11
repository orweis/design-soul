# Design System

## Design Direction
- Brand essence: **legible**. Visual tension: dense machine logic vs. plain-English answers.
- Signature moment: the hero **live Check**. A small graph (anne -> planning folder -> new-roadmap) with the question typed in mono; the relation path lights up edge by edge and resolves to `allowed: true`. Visitors can switch off the tuple "anne is viewer of folder:planning" and watch it resolve to `allowed: false`, with the reason in plain English. Computed in the page, labelled as an illustration.
- Technical ambition: none heroic. SVG + 60 lines of JS, transform/opacity only, reduced-motion respected.
- Color: monochrome slate night (tinted blue-gray, no pure black) with the brand's own green->cyan used only on the path, primary button and "allowed".

## Typography
- Display: Space Grotesk 500/700 (close to current brand). Body: IBM Plex Sans 400/500. Code: IBM Plex Mono 400/500. All Google Fonts, display=swap, preconnect.
- Scale (1.333 ratio, fluid): body 17-18px; h3 22; h2 clamp(32,4vw,52); h1 clamp(52,8vw,112). Display:body ~6:1 (top-design wants 10:1; refused, see skill notes).
- Measure 60-66ch; body line-height 1.6; headings 1.0-1.1, -0.03em tracking; text-wrap: balance on headings.

## Tokens
- Spacing: 4 8 16 24 32 48 64 96 128.
- Palette: ink-950 #0d1117-ish tinted (#0e1218), 900 #141a22, 800 #1c2430, 700 #2a3442, 500 #5b6878, 300 #9aa6b4, 100 #e6ebf0; accent green #79ED83, cyan #2BE4E0 (brand), red-dim #f2797b for denied.
- Shadows: none on cards; elevation by surface step (900 -> 800) and 1px border at 8% white.

## Components
| Component | Decision | Status |
|---|---|---|
| Header | logo, 4 text links, one filled "Get started" | built |
| Primary button | gradient fill brand, dark ink text, 48px tall | built |
| Check demo | SVG graph + tuple toggles + result line | built |
| Code block | Plex Mono, copy button with "Copied" state | built |
| Logo strip | real adopter SVGs at 55% opacity, static | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Hero speaks jargon (granular, solution, Zanzibar) | Match system/real world | 3 | plain one-liner + example | built |
| Empty terminal animation shows nothing | Visibility of system status | 3 | removed; real command | built |
| 6 CTAs above fold | Aesthetic & minimalist | 3 | 1 primary | built |
| Header pills (GitHub/Twitter/Slack) look like buttons | Consistency | 2 | text/footer | built |
| Feature icons are decorative mystery meat | Recognition | 1 | removed | built |
| Mobile header: socials row pushes hero down | Minimalist | 2 | removed | built |
| Copy button no visible feedback (old: icon only) | Gulf of evaluation (Norman) | 2 | "Copied" label swap | built |
| Demo toggles could suggest invalid states | Constraints (Norman) | 1 | only two valid tuples toggle; result always explained | built |
| Trunk test (home): site name yes, page yes, sections yes, search no | Trunk test | 1 | docs search lives on docs; linked | logged |
