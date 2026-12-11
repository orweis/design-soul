# Design System

## Design Direction
(top-design concept, set after Phase 4)
- BRAND ESSENCE: **Candour.** Plain words, kept every year.
- VISUAL TENSION: monumental serif display vs. ledger-small mono labels; a famously plain company vs. one moment of real craft.
- SIGNATURE MOMENT: **the shelf**: 49 letter spines, 1977 to 2025, set edge to edge like bound volumes. Buffett's 48 in navy, Abel's 2025 in paper-white with a navy rule. Each spine is a link to that year's letter; hover lifts it out of the shelf. Screenshot-worthy, unmistakably Berkshire, and it is the ONE action, not decoration.
- TECHNICAL AMBITION: modest by intent. CSS-only spines with vertical type, a staggered load (expo-out), no JS framework, no images.
- Restraint: Berkshire's plainness is part of its brand. Rejected from top-design: smooth-scroll library (brief forbids hijack; brand forbids gloss), magnetic buttons, custom cursor, accent orange.
- Score target: top-design 7-8 (Professional). 9+ would need motion and atmosphere the brand would reject.

## Typography
- Typefaces: Newsreader (Google, variable opsz, 400/500/600 + italic 400) for display and body; IBM Plex Mono 400/500 for dates, labels, spine years. Fallbacks: Georgia, "Times New Roman"; ui-monospace, Menlo.
- Scale (fluid clamp): display clamp(3rem, 1.2rem + 6.2vw, 7.5rem) / lh 0.95 / tracking -0.025em; h2 clamp(1.75rem, 1.2rem + 1.8vw, 2.75rem) / 1.1; lede clamp(1.25rem, 1.1rem + 0.5vw, 1.5rem) / 1.45; body 1.1875rem (19px) / 1.6; small 0.875rem; mono labels 0.75rem uppercase +0.08em.
- Display:body ≈ 120:19 ≈ 6.3:1 at 1440 (top-design wants 10:1; refused: 180px display would push the CTA below the fold; noted as a conflict).
- Measure: 34ch lede, 62ch body.
- Loading: one Google Fonts css2 request, display=swap, preconnect; ~4 woff2 files, latin subset only, est. < 150KB.

## Tokens
- Spacing: 4, 8, 16, 24, 32, 48, 64, 96, 128 (px). Between sections 96-128; within groups 8-24.
- Color: ink navy (the site's own #000080 cue, deepened) `--ink-900 #0d1440`, `--ink-700 #1f2a6b`, `--ink-500 #3b4790`, `--ink-300 #9aa1c7`, `--ink-100 #e4e5ef`; paper `--paper #f7f4ec`, `--paper-2 #efeadd`; text gray (warm-tinted) `--muted #5b5a55`. No pure black or white. Only "accent" is navy itself (monochrome tension).
- Shadows: spine hover `0 1px 0 rgba(13,20,64,.25), 0 12px 20px -8px rgba(13,20,64,.35)`; nothing else floats.
- Radius: 2px on buttons; spines square.

## Components
| Component | Decision | Status |
|---|---|---|
| Memorial band | 1 line, ink-900 on paper-2, mono date, link to release + tribute (PDF) | built |
| Header | Name set in small caps (no logo file exists on the site; name in type), address right, 5-item nav | built |
| Primary button | Filled ink-900, paper text, "PDF" tag, 48px tall | built |
| Transitional link | Text link with arrow, underline offset | built |
| Shelf | 49 anchor spines, CSS grid, vertical year in Plex Mono, author markers below | built |
| Quote band | Two quotes, then/now, italic Newsreader, attribution in mono | built |
| Plan | 3 numbered steps, each a link | built |
| Index | 4 groups, each link with update date and PDF/external tag | built |
| Footer | GEICO line, comments note, legal, copyright, unofficial line | built |

## UX Audit Findings
| Issue | Heuristic | Severity (0-4) | Fix | Status |
|---|---|---|---|---|
| No main action; 22 equal links | Nielsen 8 Aesthetic/minimalist; Krug "don't make me think" | 4 | 1 primary + 1 transitional + grouped index | fixed |
| No grouping or section names; Trunk Test fails "major sections?" | Krug Trunk Test; Nielsen 6 recognition | 3 | Header nav (Letters, Reports, Meeting, SEC filings, Companies) + labelled index groups | fixed |
| Most links open PDFs without warning | Nielsen 1 visibility; Norman Gulf of Execution (signifier) | 2 | "PDF" tag on each PDF link | fixed |
| External links (SEC, GEICO) indistinguishable | Nielsen 4 consistency | 1 | "↗" + "opens sec.gov" label | fixed |
| No search | Krug Trunk Test | 1 | Logged, not fixed: site has no search; index replaces it on home | logged |
| Visited-link purple + underline everywhere = no hierarchy | Refactoring UI hierarchy | 2 | Link styles by role | fixed |
| Mobile: two narrow columns of 27px links, 8-line wraps | Nielsen 8; mobile measure | 3 | Single column; shelf wraps into 3 rows | fixed |
| Focus states default/invisible on navy | WCAG 2.4.7; Norman feedback | 2 | 3px offset outline, ink-500 / paper on dark | fixed |
| Tiny "Updated" dates at 11px | WCAG/legibility | 1 | Mono 12px, 4.5:1 contrast | fixed |
| Spine tap targets on phone (~20px wide) | Norman slip (adjacent target); ux 44px rule | 2 | Spines 44px tall min and ≥ 24px wide; year list fallback in index | fixed |
| Gulf of Evaluation: spine hover/press feedback | Norman feedback 0.1s | 1 | Lift on hover/focus within 150ms; active press-down | fixed |

## Microinteraction Inventory
| Interaction | Trigger/Rules/Feedback/Loops | Fix | Status |
|---|---|---|---|
| Spine hover/focus | hover or focus → translateY(-10px), shadow, 180ms expo-out | reduced-motion: no transform, outline only | built |
| Load reveal | spines rise in 12ms stagger, total < 900ms | disabled under prefers-reduced-motion | built |
| Selection | ::selection ink-900 on paper | | built |
