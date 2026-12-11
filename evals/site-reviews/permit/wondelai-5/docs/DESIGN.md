# Design System

## Design Direction
- Brand essence (one word): **Decisive.**
- Visual tension: a warm, physical paper page (the Akita, the old city in Permit's own artwork) vs. the cold exactness of a single line of code.
- Signature moment: the hero check line. `permit.check(` [subject] `, "approve", "invoice:8841")` set at display size. The subject slot cycles: a person (dana@example-co), a service (billing-service), an agent acting for Dana. The decision chip and the reason update under it. Action and resource never move: the point is that only the caller changes. Reduced motion: all three rows shown stacked, static.
- Technical ambition: none beyond CSS + 40 lines of JS. No library.
- References: editorial dev-tool pages (Stripe docs headers, Linear changelog) for the restraint; Permit's own Akita/old-city artwork for warmth.

## Typography
- Display + text: Bricolage Grotesque (variable, opsz + wght 400-800), Google Fonts.
- Code: JetBrains Mono 400/600.
- Scale (fluid): body 18px -> h3 24 -> h2 clamp(36,5vw,64) -> hero code clamp(28,4.6vw,72) / hero H1 clamp(40,6.4vw,104). Display:body ratio ~5.8:1 (top-design wants 10:1; see skill_notes).
- Measure: prose max 62ch. Line height: body 1.6, headings 1.02-1.1, tracking -0.03em on display.
- Loading: preconnect to fonts.gstatic, display=swap, 2 families; fallbacks ui-sans-serif / ui-monospace.

## Tokens
- Spacing: 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96 / 144.
- Color: paper #f5f1e8, paper-2 #ece6d8, ink #17130f, ink-2 #4a4239 (AA on paper), ink-3 #6f665b (large/labels only), line rgba(23,19,15,.14).
  Accent (CTA, one per view): Akita orange #d9541e, hover #b9430f. Brand purple (collar) #5b3fd1 used only for the "subject" token in code. Decision: allow #1f7a4d, deny #b3261e.
  Dark surface (hero code slab and closing band): #17130f with paper text.
- Shadows: one, for the code slab: 0 1px 0 rgba(255,255,255,.06) inset, 0 30px 60px -30px rgba(23,19,15,.45).

## Components
| Component | Decision | Status |
|---|---|---|
| Primary button | Orange filled, 48px tall, verb+noun "Start building free", arrow nudges 3px on hover, visible 3px focus ring | done |
| Secondary | Underlined text link, never a second filled button | done |
| Code slab | Dark, mono, line numbers off, copy button with "Copied" feedback | done |
| Decision chip | ALLOW green / DENY red, uppercase mono label + reason in prose | done |
| Logo strip | Real customer SVGs, greyscale via filter, 40% ink | done |
| O/CO grid | 2x2, objection as small mono label, answer as sentence | done |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Main action not obvious: two different primary colors (nav orange "Book a demo", hero purple "Start building") | 8 Aesthetic/minimalist; Krug "main action obvious" | 4 | One primary style; one Direct CTA | done |
| Hero type over photo; right column grey text unreadable in places | WCAG contrast | 3 | Flat paper surface | done |
| "PDP", "OPAL", "ReBAC", "PBAC" used without gloss in first screen | 2 Match real world | 3 | Hero speaks plain words; jargon appears after the plan, with a gloss | done |
| Mobile hero: dog photo fills 2 screens, CTAs pushed below fold | Mobile | 3 | Mobile hero: H1, check line, CTA all in first 844px | done |
| Section sprawl, repeated claims ("not a second permission system" x4) | Get rid of half the words | 3 | 8 sections, each claim once | done |
| Empty media boxes (policy UI, video) in render | 1 Visibility of status | 2 | Removed | done |
| Trunk test (home): site yes, page yes, sections yes; search absent | Trunk test | 1 | Docs search lives in docs; logged | backlog |
| Norman gulf of execution: "Start building" doesn't say it is free | Gulf of execution (signifier) | 2 | Label "Start building free" + line under it with plan terms | done |
| Norman gulf of evaluation: nothing on the page responds to the user | Feedback | 1 | Copy install line -> "Copied" within 100ms; aria-live | done |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Check line cycle | Auto every 3.2s; pauses on hover/focus; static under reduced motion | Custom expo-out easing | done |
| Copy install | Click -> clipboard -> label "Copied" 1.6s | aria-live polite | done |
| Section reveal | IntersectionObserver, 16px rise + fade, once; none under reduced motion | content visible without JS | done |
