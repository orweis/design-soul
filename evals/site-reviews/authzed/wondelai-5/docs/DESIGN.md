# Design System

## Design Direction
- **Concept (top-design)**: BRAND ESSENCE: *certain*. VISUAL TENSION: monumental display type vs. tiny exact monospace tokens; dark operating room vs. one warm paper chapter for proof. SIGNATURE MOMENT: the hero's permission check set as architecture — `agent:support-bot · invoke · tool:search_docs` in large mono, with a giant `true` — and a "Revoke" button that removes the relationship and flips it to `false` on the spot (undo restores). TECHNICAL AMBITION: none heavy on purpose; < 2 KB of JS, CSS-only motion.
- Personality: precise, calm, engineer-to-engineer. No AI-gradient (the current orange->pink->purple headline gradient is cut; logo colours remain in the logo only plus one accent).
- References: the site's own Cloud-page before/after code; terminal output; Swiss grid.

## Typography
- Families: **Geist** (400/500/600) for display and text, **Geist Mono** (400/500) for tokens, labels and code. One superfamily = two families, contrast by structure (sans vs mono).
- Scale (fluid clamp): display 44->104px (-0.045em), h2 32->56px (-0.03em), h3 20-22px, body 17-18px / 1.6, small 14px, mono label 12.5px uppercase +0.08em. Display:body ≈ 6:1 (not 10:1 — see conflicts).
- Measure: body max 62ch; hero sub 46ch.
- Loading: Google Fonts CSS2 with `display=swap`, latin subset via `text=`-free default; preconnect; total < 200 KB target.

## Tokens
- Spacing: 4 · 8 · 16 · 24 · 32 · 48 · 64 · 96 · 128 (section padding 128 desktop / 80 mobile; within-group 16-24).
- Colour (dark, tinted to the logo's purple): ink-950 #0F0B14 · ink-900 #151019 · ink-800 #1D1723 · line rgba(241,240,242,.10) · text-1 #F1F0F2 · text-2 #BDB6C4 · text-3 #8F8798. Accent (logo orange) #FFB471 — primary CTA and the `true` answer only. Signal coral (logo) #F0546C — the `false` answer only. Paper chapter: #F3EFE8 bg, #1A1420 text, #5E5566 secondary.
- Shadows: none on dark; one two-part shadow on the demo panel. Radius: 6 (buttons), 14 (panels).

## Components
| Component | Decision | Status |
|---|---|---|
| Primary button | Filled accent, ink text, verb+noun "Book a demo" | done |
| Transitional CTA | Text link with mono arrow "Run SpiceDB locally" | done |
| Check panel (signature) | 3 token rows + answer; Revoke/Restore toggle with aria-pressed, aria-live answer | done |
| Logo row | 7 real customer SVGs from authzed.com, monochrome at 55% | done |
| Before/after code | Their own code, condensed, side by side; mono 13.5px | done |
| Proof band | Paper chapter; 1 big quote (OpenAI) + 2 small (Turo, Reddit) | done |
| Plan | 3 numbered API calls | done |
| Run options | 4 columns: Open source, Cloud, Dedicated, Self-hosted (from /pricing) | done |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| No single primary action in hero (two outline buttons) | Aesthetic & minimalist / one primary CTA | 3 | filled primary + text link | done |
| "Learn more" says nothing | Match real world / clear labels | 2 | "Run SpiceDB locally" | done |
| Jargon in H1 ("AuthZ") for non-specialists | Match between system and real world | 2 | "permissions system" in H1; "AuthZ" dropped | done |
| Four near-identical case-study cards interrupt each section | Consistency / minimalism | 3 | one proof band | done |
| Hero "SHOW CODE" toggle on diagram hides the code behind a tab | Recognition over recall | 1 | code shown inline in villain block | done |
| Mobile: hero CTAs stack as two full outline pills, logos only 2 visible | Mobile / hierarchy | 2 | primary full-width, link below; logos wrap 3-up | done |
| Trunk test (home): site name yes, page yes, sections yes, search no | Trunk Test | 1 | search lives in Docs; logged, not added | logged |
| (Norman) Demo toggle: state must be visible and reversible | Gulf of evaluation | 2 | pressed state, answer text + colour + word, "Restore" undo | done |
| (Norman) Demo could be mistaken for a live system | Conceptual model | 2 | caption "Illustration — not a live system" | done |
| (Norman) Demo form is off-page; not audited | Gulf of execution | — | owner to audit form | open |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Revoke | click -> relationship row struck through, answer flips true->false, live region announces | reduced-motion: no transition | done |
| Load reveal | hero lines rise 12px, staggered 80ms, custom easing | off under prefers-reduced-motion | done |
