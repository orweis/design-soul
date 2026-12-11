# Design System

## Design Direction
- Brand essence: **verdict**. Visual tension: warm paper calm vs. a hard, instant yes/no.
- Signature moment (top-design): **the verdict panel**. In the hero, a decision record (principal, action, resource, the policy rule that matched) ends in ALLOW or DENY set in display type at ~150px. It cycles through three requests: a person, a service, an AI agent acting for a person. Each verdict lands with a short stamp motion (custom easing). Reduced motion: one static record (the DENY for the agent).
- Labelled "Illustration of a Cerbos check" so it cannot pass as a product screenshot.
- Personality references: printed receipts / court stamps; Locomotive-style monochrome + one accent.
- Excluded on purpose: smooth-scroll library, pinned sections, custom cursor, generated imagery.

## Typography
- Display: Bricolage Grotesque 700/800 (Google Fonts), tracking -0.03em, line-height 0.95-1.05.
- Body/UI: IBM Plex Sans 400/500/600, 18px body, line-height 1.6, measure max 62ch.
- Data/code: IBM Plex Mono 400/500 (same superfamily as body).
- Scale (desktop): 14 / 16 / 18 / 22 / 28 / 40 / 64 / 96; verdict 150. Fluid via clamp(). Display:body ratio ~ 8:1 hero, 8.3:1 verdict:body.
- Loading: one <link> with display=swap, preconnect; only the weights above. Budget < 200KB fonts.

## Tokens
- Spacing: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128.
- Neutrals (warm-tinted): paper #F7F4EC, paper-2 #EFEADD, line #DCD5C3, ink-400 #8A8371, ink-600 #5B5546, ink-800 #2A2720, ink-900 #17150F.
- Cerbos yellow: 100 #FFF3CC, 300 #FFD866, 500 #FFC11E (brand, from their mark), 700 #C78F00, 900 #5C4200.
- Semantic: allow #2E7D4F, deny #C2410C (on dark panel: allow #7BD8A0, deny #FF8A5B).
- Radius: 6 (buttons), 14 (cards), 22 (verdict panel). Shadows: sm 0 1px 2px rgba(23,21,15,.06); lg 0 24px 48px -16px rgba(23,21,15,.35).

## Components
| Component | Decision | Status |
|---|---|---|
| Primary button | Yellow 500 fill, ink-900 text, 600 weight, arrow; one per view | built |
| Transitional CTA | Text link with underline offset, never a second filled button | built |
| Nav | 5 items max + GitHub count + one button | built |
| Verdict panel | ink-900 surface, mono metadata, display verdict | built |
| Logo strip | grayscale real files, 28px height | built |
| Policy snippet | mono, line numbers, matched line highlighted yellow | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| Hero CTAs "Book a demo"/"Try Cerbos" + nav "Try Cerbos"/"Book a call": same actions, different names | Consistency & standards | 3 | One name per action | fixed |
| Tabs (Security/Engineering/IAM) hide 2/3 of benefits; icons-only meaning | Recognition over recall; aesthetic-minimalist | 3 | Visible single list grouped by identity type | fixed |
| Jargon wall: PAP, PDP, PEP, NHI, PBAC, event-time, admin-time | Match real world | 2 | Plain verbs first, acronyms as secondary labels | fixed |
| 30+ distinct words in "Authorization software that scales" grid with no explanation | Aesthetic-minimalist | 2 | Cut to deploy options + models line | fixed |
| Testimonial carousel duplicated, no control visible in capture | User control | 2 | Static quotes | fixed |
| Trunk test (home): site/page/sections clear; "you are here" n/a | Trunk test | 0 | - | pass |
| Gulf of execution: "Try Cerbos" does not say it is free or what happens | Norman: execution | 2 | "Try it free" + "No card. Up to 100 monthly active principals." | fixed |
| Gulf of evaluation: CTA hover/focus states | Norman: evaluation | 1 | Visible yellow focus ring, hover lift | fixed |
| Booking form itself not reviewed | Norman: execution | ? | out of reach | not checked |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Verdict cycle | timer 3.2s / 3 records / stamp-in 380ms expo-out / loops, pauses on hover & when tab hidden | reduced motion = static | built |
| Button hover | pointer / lift 2px + arrow nudge 4px / 180ms | - | built |
