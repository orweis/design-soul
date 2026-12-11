# Design System

## Design Direction
- Brand essence: **delegation** (one word: *relief*).
- Visual tension: the endless hill vs the single, small decision at the top; heavy dusk vs one ember spark.
- Signature moment: **The call at the top.** The real boulder artwork fills the first screen; a decision card sits on the hill — "The launch is ready. Ship it on Monday?" — and the visitor can answer it (click or keys 1/2). The card confirms "Sent to 3 agents", the boulder's glow brightens, Undo is offered. The visitor does the product's core act within five seconds.
- Technical ambition: none that costs speed. Static HTML, one small inline script, CSS-only reveal choreography with custom cubic-bezier easing; everything still under `prefers-reduced-motion`.
- Color approach: monochromatic tension — dusk indigo dominant, ember (#fa934e from the logo tile) as the only accent, and only on: Direct CTA, "waiting on you" markers, the chosen option.
- Not done (on purpose): smooth-scroll library, pinned scenes, custom cursor, parallax.

## Typography
- Display: Bricolage Grotesque 600-800 (Google Fonts, latin subset, `display=swap`). Body/UI: Instrument Sans 400/500/600. Code: system monospace stack (no download).
- Scale (px, ~1.25 step, fluid via clamp): 13 · 15 · 17 (body) · 20 · 25 · 32 · 44 · 64 · hero clamp(52px → 112px). Display:body = 112:17 ≈ 6.6:1 on desktop (top-design asks 10:1; judged too loud for a utility product — see notes).
- Measure: body ≤ 62ch. Line height: body 1.6, headings 1.02-1.15. Tracking: display −0.035em.
- Loading: 2 families via one `<link>`; preconnect; budget < 200 KB (estimated ≈ 110 KB woff2 for the weights used). Fallbacks set on every stack.

## Tokens
- Spacing: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128.
- Dusk: 50 #f3f0fa · 100 #e6e0f5 · 200 #cbbfeb · 300 #a796dc · 400 #8d71e6 · 500 #6b52c2 · 600 #4c3a94 · 700 #3b296b · 800 #251a4a · 900 #160f2e · 950 #0e0a1f.
- Warm grays (paper): 0 #fbf9f6 · 50 #f4f1ec · 100 #e9e4dc · 300 #c9c1b5 · 500 #8a8173 · 700 #4f483f · 900 #1d1a17.
- Ember: 300 #ffc29a · 400 #fa934e · 500 #e8742c · 600 #d96533 · ink-on-ember #2a1407.
- Shadows: sm `0 1px 2px rgba(14,10,31,.08)`; md `0 1px 2px rgba(14,10,31,.08), 0 8px 24px -8px rgba(14,10,31,.18)`; lg `0 2px 4px rgba(14,10,31,.12), 0 24px 60px -20px rgba(14,10,31,.45)`.
- Radius: 8 (controls), 14 (cards), 999 (pills).

## Components
| Component | Decision | Status |
|---|---|---|
| Primary button | Ember fill, dark ink text (contrast ≈ 8:1), 48 px tall, one per view | built |
| Secondary | Text link with arrow, no fill | built |
| Command line | Mono, wraps on mobile, Copy → "Copied" in place, aria-live | built |
| Decision card | Question, from-agent line, numbered options (keys 1-2), recommendation, result state with Undo | built |
| Section heading | Eyebrow (13 px, caps, tracked) + display H2 | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| 7 exits near the fold | 8 Aesthetic & minimalist / one primary CTA | 3 | One Direct, one Transitional | fixed |
| "Decision center" label | 2 Match with real world (Krug: clever loses to clear) | 3 | "task tracker your agents keep" | fixed |
| Same example shown 3-4 times | Krug: cut half the words | 3 | Merge into one Decisions section | fixed |
| 5 use-case tabs hide content behind clicks | 6 Recognition over recall | 2 | Cut; one line naming the teams | fixed |
| Hero animation loops with a "Pause the animations" control | 3 User control | 1 | Concept animates once, honours reduced motion; no loop | fixed |
| Trunk test (home): site ✓, page ✓, sections ✓ (nav), options ✓, search ✗ (no site search; docs have none visible) | Trunk test | 1 | Logged; docs search is out of scope | logged |
| Command truncates on mobile | 1 Visibility | 2 | Wrapping code line | fixed |
| Gulf of execution: "Get started" vs "Create a workspace" — two labels for one door | Norman: signifiers / 4 Consistency | 2 | One label everywhere: "Connect your first agent" | fixed |
| Gulf of evaluation: copy button feedback | Norman: feedback < 0.1 s | 1 | "Copied" swap + aria-live | fixed |
| Demo decision: no way back after a pick | Norman: undo over confirm | 1 | Undo link restores the question | fixed |
| Sign-up hand-off: nothing tells the visitor what happens after the click | Norman: mapping / feed-forward | 2 | Feed-forward line under CTA: "Sign up, name a workspace, approve your agent in the browser." | fixed |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Hero decision | click or 1/2 → card swaps to result, glow brightens 600 ms, Undo | — | built |
| Copy command | click → clipboard, label "Copied" 1.6 s | — | built |
| Reveal on enter | IntersectionObserver adds class once; 40 ms stagger; cubic-bezier(.16,1,.3,1); off under reduced motion | — | built |
