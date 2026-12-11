# DESIGN.md — keycloak.org home concept

## UX Audit Findings (ux-heuristics, Phase 2; Norman gulfs, Phase 8)
| Issue | Heuristic | Sev | Fix | Status |
|---|---|---|---|---|
| Two equal hero buttons; "Get Started" lands on a 40-link index | Krug #1 don't make me think / N8 one primary CTA | 3 | One command, one filled button, text link for other platforms | done |
| Feature prose blocks of 60-90 words each, then the same features again as a 12-tile grid | Krug #3 half the words; N4 consistency | 3 | 4 grouped lists, ~6 words per item | done |
| "Adapters" tile — Node.js adapter is end-of-life per Dec 8 news | N2 match real world | 2 | Dropped "Adapters"; say "any app that speaks OIDC or SAML" | done |
| Icons (Font Awesome) carry no meaning (key, cloud, cloud) | mystery meat | 2 | No icons; text labels | done |
| No search in header | Trunk test (search) | 1 | Docs has search; kept nav to 5 + GitHub. Logged, not fixed. | backlog |
| Command must be retyped from docs | Gulf of execution | 3 | Command on home with Copy button | done |
| No feedback on copy | Gulf of evaluation | 2 | Button text → "Copied", aria-live, <0.1s | done |
| Long command truncation on phone | Constraint | 2 | Wraps at flags, no horizontal scroll needed | done |
| Trunk test | | | Site: logo top-left ✓, page: H1 ✓, sections: nav ✓, options: one CTA ✓, search ✗ (docs only) | logged |

## Tokens (refactoring-ui, Phase 3)
- Spacing: 4 8 16 24 32 48 64 96 128 (px). Between-group > within-group.
- Palette (tinted greys from logo #4d4d4d): ink-950 #121417, ink-900 #1a1d21, ink-800 #24282d, ink-600 #4a5058, ink-400 #8a9099, ink-200 #d5d8dc, paper-50 #f6f5f1, paper-100 #ecebe6.
- Accent: logo cyan #00b8e3 (cyan-400), cyan-300 #4fd3f0 for text on dark, cyan-700 #00708c for text/links on paper (AA 4.9:1). Accent only on CTA, command prompt, SSO "signed in" lights, links.
- Shadows: sm 0 1px 2px rgba(0,0,0,.06); lg 0 24px 48px -12px rgba(0,0,0,.45) (only the screenshot).
- Grayscale check: hierarchy reads by size (H1 ~ 9:1 to body) and weight; cyan not needed to find the CTA (button is the only filled light shape on dark).

## Components
| Component | Decision | Status |
|---|---|---|
| Command block | Mono 17px, prompt `$` in cyan, line breaks at flags with `\`, copy button | done |
| Primary button | cyan fill, ink text, 48px tall | done |
| Proof band | One huge figure (CERN) + two secondary | done |
| Capability groups | 4 columns, left aligned, headings + short lines | done |

## Typography (web-typography, Phase 4)
- Display: Bricolage Grotesque 700/800 (variable, opsz). Body: IBM Plex Sans 400/600. Code: IBM Plex Mono 400.
- Scale: clamp-based; H1 clamp(56px, 8.4vw, 132px) / lh 0.92 / tracking -0.035em; H2 clamp(36px,4.4vw,64px) / lh 1.0; body 18px / lh 1.6; small 14px.
- Measure: prose max 62ch.
- Loading: Google Fonts css2, display=swap, 5 files, preconnect. Estimated <180KB woff2 latin.
- Display:body ratio at desktop ≈ 132:18 = 7.3:1 (top-design asks 10:1; see conflicts).

## Design Direction (top-design)
- Brand essence: **ownership** (your users, your servers).
- Visual tension: monumental type vs. a small, exact terminal line; graphite vs. one cyan spark.
- Signature moment: "Sign in once" — real Keycloak login screen; a cyan pulse runs from it and six app tiles flip to "signed in" one after another. Static (all signed in) under reduced motion.
- Technical ambition: CSS-only choreography + one IntersectionObserver; no libraries.
- Motion: custom cubic-bezier(0.16,1,0.3,1); load stagger 0-900ms; no smooth-scroll library (brief forbids scroll hijacking — see skill notes).
