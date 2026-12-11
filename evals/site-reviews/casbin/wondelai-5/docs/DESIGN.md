# Design System

## Design Direction
(top-design) Brand essence: **ledger**. Visual tension: monumental editorial serif vs. strict monospace rows. Signature moment: the hero's live ledger — policy rows you can switch off, and the `Enforce` verdict flips instantly with the granting rows highlighted. Technical ambition: honest, tiny (≈4 KB) in-page evaluator of the README's RBAC example; no framework.
Atmosphere: warm paper (#f5f2ea) and ink (#16141f), Casbin violet (#4b3fb0) as the one accent for CTAs/links; semantic green for allow and vermilion for deny, used only inside the ledger. Rejected: the current purple-to-blue gradient hero (top-design's "AI gradient"), smooth-scroll libraries, custom cursor.
Motion: one choreographed load (headline lines rise, ledger rows stagger in), verdict flip on toggle; custom cubic-bezier(.16,1,.3,1); all off under prefers-reduced-motion.

## Typography
- Display: Instrument Serif 400 (+italic) — headlines only, clamp(3rem, 7vw, 6.5rem), tracking -0.02em, line-height 0.95-1.05.
- Body: IBM Plex Sans 400/500/600, 18px, line-height 1.6, max 62ch.
- Code: IBM Plex Mono 400/500, 15px.
- Scale ≈ 1.25: 14 / 16 / 18 / 22 / 28 / 36 / 52 / 104 (display:body ≈ 6:1 on desktop — below top-design's 10:1; deliberate, body stays readable).
- Loading: Google Fonts CSS with display=swap, preconnect; fallbacks Georgia / system-ui / ui-monospace. Est. payload < 150 KB woff2.

## Tokens
- Spacing: 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96 / 128.
- Ink: #16141f · ink-2 #4a4658 · ink-3 #6d6880 · rule #dcd6c8 · paper #f5f2ea · paper-2 #ebe6da · card #fbf9f4.
- Accent violet: 50 #efedfb · 300 #a59cf0 · 500 #4b3fb0 · 700 #362c8a · 900 #1f1856.
- Allow #1f7a4d / bg #e3f1e8 · Deny #b4401f / bg #f8e4dc.
- Shadows: sm 0 1px 2px rgba(22,20,31,.06); lg 0 1px 2px rgba(22,20,31,.08), 0 24px 48px -16px rgba(22,20,31,.18).

## Components
| Component | Decision | Status |
|---|---|---|
| Primary button | filled violet-500, ink text never; one per viewport | built |
| Secondary action | text link with arrow | built |
| Ledger | mono rows, toggle per row (button, aria-pressed), verdict pill | built |
| Install line | language tabs (radio-like buttons) + copy button with "Copied" feedback | built |
| Proof marks | grayscale, 28px tall, labelled "From the adopters list on casbin.apache.org" | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Two equal CTAs in hero | Aesthetic & minimalist / one primary CTA | 3 | one primary | fixed |
| Rotating headline word | Visibility / don't make me think | 2 | static | fixed |
| Language picker = 17 unlabeled icons | Recognition, labels (mystery meat) | 3 | text tabs | fixed |
| Jargon ("PERM metamodel") before value | Match real world | 2 | plain words; jargon later | fixed |
| Editor shown as screenshot (false affordance: looks interactive, isn't) | DET affordance | 2 | real interactive ledger + link | fixed |
| Nav: 9 items + language + search + theme | Minimalism | 1 | home nav cut to 4 + CTA (docs keep full nav) | fixed |
| Ledger toggle: Gulf of Execution — is a row clickable? | DET signifier | 2 | switch glyph per row + caption "Click a row to switch it off" | fixed |
| Ledger: Gulf of Evaluation — what changed? | DET feedback | 2 | verdict flips < 0.1 s; granting rows highlighted; explanation line | fixed |
| Ledger: slip recovery | DET undo | 1 | toggle again; "Reset" link | fixed |
| Copy button feedback | Visibility of status | 1 | "Copied" for 1.5 s, aria-live | fixed |

Trunk test (home): site = logo+name top-left ✓; page = home ✓; sections = 4 nav items ✓; options = one CTA ✓; search = not on home (docs have it) — logged, sev 1.
