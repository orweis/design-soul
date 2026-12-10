# Review: Permit.io home page concept

Unofficial concept. Every role below was done by the lead in sequence: this harness has no subagent tool. Each is labelled self-review. The blind read-back is the step most damaged by this and its result is **not a blind result**.

## Builder record (Hallmark 2.0.0, custom route)
- Scaffold: `theme.mjs scaffold --custom`; tokens in `after/assets/tokens.css`, base in `after/assets/base.css`; stamp and critique at the top of the `<style>` in `after/index.html`.
- **Sequence deviation:** the whole page was written before the first lint, not hero first with `--stage hero`. The hero was then checked on its own renders (below) before section fixes, but the order in Hallmark's Step 6 was not followed.
- Sweep, final: `sloplint index.html --render --genre modern-minimal` → **0 FAIL, 0 WARN, 0 REFLEX; 1 WAIVED (49b), 1 ANSWERED (F20), 3 DISMISSED (42, 58 page total 510 words, 58 window of 95 words at y=400)**.
- Sweep history: run 1, 20 FAIL (scaffold placeholders, 34 overflow at 375, 58 screen budget) + 13 REFLEX (49b wraps) + 3 WARN; run 2, 3 FAIL (19 "Nexus", 34, 58); run 3, 1 FAIL (58); runs 4 to 8 clean of FAIL.
- **Gate 19 note:** sloplint flagged "Nexus" as a startup cliché. It is the subject's real product name (Nexus PDP). The FAIL cleared when the figures section named its product ("Nexus PDP, measured server-side.", from the site's own label "PERMIT NEXUS PDP / MEASURED, SERVER-SIDE"), which takes the name to three mentions and triggers the linter's own exemption. The change is honest (the figures belong to Nexus PDP and the section did not say so), but the pass came from the exemption, not from the gate agreeing.
- Hero review: **in-thread** (no subagent). Read `review-hero.md`, re-read the 1280, 1440 and 1920 folds cold. First word `fix`, 2 findings: (1) at 1440 the head broke "Authenticat/ion" mid-word (h1 too large for a 5/12 column), **resolved** (6/6 columns, `--text-hero` capped at 4rem); (2) at 1280 x 800 the record overran the fold and hid "decided by", **resolved** (reason at `--text-xl`, verdict capped at 8.5rem). Custom-run question, "would a model make this screen?": a model makes a code block or a glowing diagram here; a verdict word at display size with a sentence reason is not the baseline. hero-review: in-thread · 2 findings · 2 resolved.
- Finish review: **in-thread**. First word `ship`. What it is about: one authorization decision, then how it is made and where else it is made. What a visitor remembers: the green "Allow" and the sentence about Dana's invoice; second, the dog at the end. Findings: (1) **Seen before:** the three-figure row and the 14-logo grid are category-standard forms; kept because they carry real facts. (2) **Carried:** the record's field names recur in the five steps, but the record itself is not seen again; the agents band does not show its decision. Unresolved; showing a second decision would mean inventing one. (3) **Clean:** nothing without a job; the dark band's top padding is generous at 1440. Idea line describes the page: yes; largest gap is (2). Must not be diluted: the verdict size and the reason sentence. finish-review: in-thread · 3 findings · 0 resolved 3 accepted.

## Stage 6 first-screen gate (self-review, on the render)
| Check | Result |
| --- | --- |
| Five-second read | "An authorization service that answers allow or deny with a reason; for developers; next: Start building." Pass (self) |
| Swap test | Cerbos could say "decides what" but not "Permit decides what"; the record's reason sentence is Permit's own example. Pass with a caveat: the form (allow/deny record) is a category form |
| Idea visible, leads on | Yes; record ends at "decided by PDP in your VPC", next section opens with logos and "Decisions run in your network" |
| Head, sentence, action at 1280 x 800 and 390 | Yes at both (`after/.hallmark/shots/index-1280x800.png`, `after/after-mobile-fold.png`) |
| Not the generated baseline | No gradient word, no dark glow, no mono eyebrow, no bento. Pass |

## Blind reader (self-review, NOT blind)
Masked renders: `design-soul/readback/masked-desktop-fold.png`, `masked-desktop-full.png`, `masked-mobile-fold.png` (wordmark text and logo hidden). Name list given (shuffled): Okta, OpenFGA, Permit.io, Casbin, Cerbos, Keycloak, Open Policy Agent.

The lead wrote the brief, so these answers are reconstructed, not observed. Recorded for form, not as evidence.
1. "A hosted authorization service that returns allow or deny with the reason attached, for apps, APIs and AI agents; for platform and security engineers; I would click Start building."
2. Permit.io. Told by: the Akita in the factory illustration and the close (the mascot is on every Permit page), "Software Factory Security", OPAL. Without the dog, Cerbos is the likeliest confusion.
3. Believes authorization is infrastructure and that agents need the same check as people. Left out: a hero picture of "security", a CTA band after every section, a code tab block.
4. Eye: "Allow", then the headline, then Start building. Right order for a demonstration.
5. Remember: the green "Allow" and "amount 4,200 is under her 10,000 limit".
6. Habit: the three-figure row; the logo grid. Doubted fact: none, all traced to the home page.
Second pass with `intent.md`: idea found in the first screen (record), in the ordinary place named in advance (the five steps: each names its record field) and in one of the reader's own (the footer tagline: "Runtime Access Control for the AI Era" survives there, but the idea is not in the footer; it goes quiet there as planned). Never list: castle hero absent (hero); no coloured word in heads (all heads one colour); no eyebrows or tracked caps (labels in body face); CTA repeats 3 groups instead of 11; only the site's own decision shown. Old site did better: recognisability at a glance (the dog large in the first frame), and it said more about RBAC/ABAC/ReBAC, delegation and the policy editor on the home page.

## Task walk (lead, real headless Chromium; scripts in the scratchpad, screenshots in `design-soul/walk/`)
Task, in the visitor's words: "I want to start building with Permit, or talk to someone, from my phone or with a keyboard."
| Where | What happened | Should have | Disposition | Recheck |
| --- | --- | --- | --- | --- |
| 390, announcement link | "Learn more" target 22px tall (under WCAG 2.2 2.5.8's 24px) | ≥24px | Fixed: 32px min-height | 32px, pass |
| 375, nav | Closed `<details>` menu list still laid out (Chromium `content-visibility`), running 20px past the screen under the clip | No overflow | Fixed: `.menu:not([open]) ul { display:none }` | 0 elements past edge at 320 and 375 |
| 320, hero and factory | Record and figure ran 9px past the screen (auto grid track) | No overflow | Fixed: `minmax(0,1fr)` tracks, verdict min 4.5rem | pass |
| 390, nav | Book a demo + Menu wrapped to a second row | One row | Fixed: Book a demo moves into the menu under 26rem | pass (`after/after-mobile-fold.png`) |
| 390, touch | Start building 154 x 48 at y≈386, first screen; menu opens by tap, 7 links visible | — | — | pass |
| 1440, keyboard | Tab order: skip link, Learn more, wordmark, 6 nav links, GitHub, Get Started, Book a demo, Start building, Talk with our engineers; every stop has a solid 2px purple ring, instant; all in view | — | — | pass |
| Reduced motion + images blocked | Page reads in order; alt text names each logo and both illustrations; the close loses its picture and leaves its left column empty | Acceptable | Accepted | — |
| 200% text at 1280 | Desktop nav ran 21px past (clipped) | Wrap | Fixed: nav wraps at desktop | pass |
| 200% text at 320 (stricter than 1.4.4 asks) | Body 566px wide: two nowrap buttons and the staircase overflow, clipped | Reflow | **Not fixed**: nowrap buttons are a Hallmark Floor (49a); residual | open |
| 320, long label | Subject replaced with a 120-character agent and email: wraps inside the record, no overflow | — | — | pass |
| Console | No errors, no failed requests from the page itself | — | — | pass |
| Links (bar, nav, hero, footer: 27 unique) | 23 return 200 on www.permit.io and github.com; docs.permit.io, app.permit.io, io.permit.io/slack, permit-io.instatus.com could not be resolved from this sandbox (allowlist), not checked | — | Unverified | — |

## The four checks
1. **True: pass (self).** Every figure, logo, name and line traces to `before/before-text.txt` or the captured footer links. Logos and mark downloaded as served. Two illustrations are the site's own; neither stands in for product evidence. No generated images. The example decision is the site's own, word for word.
2. **Particular: unverified.** The self-read picked Permit.io, but the reader knew the answer. Without the Akita the record form could be read as Cerbos.
3. **Decided: pass (self).** Largest choice: the verdict "Allow" as the hero picture. What a typical page has and this one lacks: a symbolic hero image, and a CTA band after every section.
4. **Deep: partial.** The idea is findable in the five steps (each names its record field) and in the hero; not in the footer, the 404 (not built: one-page concept) or the share card (none).

## Detail pass (lead)
Curly apostrophes in world’s and developer’s; non-breaking spaces in "10,000 limit", "5.6 ms", "11.3 ms"; no em or en dashes in copy (the site's dashes became commas: listed in summary); heads balanced; one primary button recipe (orange, navy ink at 6.5:1 rather than the site's white on orange at about 3:1); `::selection`, caret and scrollbar themed by base.css; title, description, favicon present; no share card (absent); headings in order h1 → h2 → h3.

## Sorted outcome
1. Broken or invented facts: none found.
2. Blocked tasks: none; four outbound hosts unverified.
3. Read-back: not run blind. Reported as a miss.
4. Craft: 200% text at 320 overflow (open); record not carried past the fifth section (open).
5. Preference: the dog could return to the first screen at a small size (recorded, not acted on: the refusal is the point).
