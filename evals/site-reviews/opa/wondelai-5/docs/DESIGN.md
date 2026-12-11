# Design System

## Design Direction
- top-design concept: BRAND ESSENCE "verdict". VISUAL TENSION: human question (warm paper, grotesk prose) vs machine answer (night console, mono code, a filled ALLOW/DENY block). SIGNATURE MOMENT: the hero Decision Console — flip three real input fields of OPA's own payments policy; the failing condition lines light up and the verdict block turns green ALLOW / vermilion DENY. Results are the 18 real outputs from the Playground `/v1/evaluate`; "Run this request" opens the exact state in the Playground. TECHNICAL AMBITION: deliberately low — no framework, ~3KB of JS.
- Closing typographic moment: `default allow := false` set in mono at ~92px, then "Everything is denied until a rule says yes."
- Rejected from top-design: smooth-scroll library (Lenis), scroll pinning, custom cursor — brief forbids scroll hijacking/cursor, and for a docs-heavy dev audience they cost more than they give.
- Self-review (top-design + steve-jobs): before 6.4/10 — the verdict, the whole point of the console, vanished in the squint test (small outlined box). Fixed: verdict became a full-width filled band with a 64px word; after 7.0/10.

## Typography
- Space Grotesk 400/500/600/700 (display + body), JetBrains Mono 400/600 (code, console, closing line). Google Fonts, display=swap, 2 families, fallbacks set. Mono ligatures off (`==` and `<=` must read as typed).
- Scale: 13.5 / 15 / 17-18 / 21 / 26-28 / 38-64 (h2) / 52-96 (h1). Display:body ≈ 5:1 (top-design asks 10:1; not met on purpose, see summary).
- Body 18px desktop, 17px phone; measure ≤ ~65ch (lede max 31em); line-height 1.55-1.6 body, 0.98-1.15 headings; `text-wrap: balance` on headings.

## Tokens
- Spacing: 4/8/16/24/32/48/64/96/128.
- Colour: paper #f5f3ee, paper-2 #ece9e2, line #d9d4ca, ink #15171a / #454a52 / #6a6f78 (tinted greys); night #121519 / #1b2026 / line #2b323a; allow #1f9d63, deny #e0532e (also selection + focus + eyebrow dot accent).
- Shadows: two-part (tight + soft) on primary button and console only.

## Components
| Component | Decision | Status |
|---|---|---|
| Primary button | Ink filled pill, one per viewport, repeated at close | built |
| Decision Console | Segmented controls (only valid inputs), gutter dots per condition, filled verdict band, aria-live | built |
| Use-case tabs | ARIA tabs with arrow keys; policy / input / decision panes, outputs from Playground | built |
| Adopter logos | 11 logos verified in ADOPTERS.md, greyscale, labelled | built |
| Community list | Slack, GitHub, Contribute, Ecosystem as quiet rows beside the closing CTA | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| No headline; message is a grey 20px sentence | Krug: what is this site? | 4 | H1 + lede | fixed |
| Main action not obvious; no hero button | N8 aesthetic/minimal, Krug: main action | 4 | One primary button | fixed |
| "Loading..." text left in hero and examples | N1 visibility of system status | 3 | Static outputs, no pending state | fixed |
| Mobile fold mostly blank; code overflows | N8 / mobile | 3 | Stacked layout, code scrolls inside its box | fixed |
| Icon-only GitHub/Slack/theme icons in nav | Mystery-meat nav | 2 | Text labels | fixed |
| Empty blue video box | N1 | 2 | Removed; talk kept as link in backlog | fixed (link dropped from home) |
| Output appears above/below input inconsistently in examples | N4 consistency | 2 | Fixed order policy → input → decision | fixed |
| Gulf of execution: "edit the rego or input" in free text invites syntax errors on a first visit | Norman: constraints | 2 | Home uses constrained segmented inputs; free editing stays in Playground | fixed |
| Gulf of evaluation: result "{allow:false}" with no reason | Norman: feedback | 2 | Failing lines highlighted + one-sentence reason | fixed |
| Trunk test (home): site ✓, page ✓, sections ✓, options ✓, search ✗ | Krug trunk test | 2 | Search omitted in concept (nav simplified); backlog: restore search box | logged |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Change input | click segment → lookup → lines + verdict repaint, verdict scale-in .55s expo-out | reduced-motion disables | built |
| Load | staggered rise 0.05-0.6s, custom cubic-bezier | reduced-motion disables | built |
