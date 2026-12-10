# Review: OpenFGA home page concept

Unofficial concept built from openfga.dev as captured 9 and 10 December 2026. **No subagents were available: every reader below is the lead in the same context, labelled self-review. The blind read-back is not blind.**

## Soul statement, four lines (for the owner to correct)
- Who, when: an engineer about to add per-object sharing, deciding whether to run the Docker command (tier 2 + 5, inferred-low).
- Job: answer "may this user do this to this object?" from rules the team can read, outside application code (tier 2, inferred-high; "Move authorization logic outside of application code").
- One detail: the Direct Access guide's tuple, `user:bob` editor `document:meeting_notes.doc`, and its two checks, true and false (tier 2, observed).
- Belief: "The modeling language is powerful enough for engineers, but friendly enough for other stakeholders on your team as well." (tier 2, observed).

Inferences the direction depends on, and what would overturn them: see `soul.md`.

## Hallmark Picks block (custom)
- **Idea** · the product's own question asked and answered on the first screen
- **Look** · paper oklch(98.4% 0.006 150) (tinted from the brand green), ink deep green-black, the brand green #79ed83 as the one committed slab (from the site CSS), the old slate #272b33 kept for the adopters band; Archivo, one family, expanded 800 for heads; JetBrains Mono for code only; wordmark and icon as captured
- **Chrome** · nav: wordmark left, Docs/API/Project/Blog then community links (GitHub | 6267, Twitter, CNCF Slack, Ask AI); a details menu under 64rem · footer: icon, four links, legal sentence verbatim
- **Hero** · head left, green check slab right; a two-way radio check that works without script (CSS `:has`)
- **Signature** · `user:bob` ●│editor│● `document:meeting_notes.doc`, and `{"allowed":false}` for viewer
- **Sections** · Hero (check) · Quick start (Docker block + four guide steps ending at Perform a Check) · Model (verbatim excerpt + chain diagram) · Adopters (21 logos on slate) · Works with your code (dl) · Built in the open (CNCF dates + two link lists) · Footer
- **Material** · real: all copy, links, 21 logos, CNCF icon, docs examples · pictures: none, product data drawn · absent: speed figures, quotes, Playground capture
- **Outcome** · Floor 0 FAIL · Reflex 0 open (0 waived) · WARN 0 open · dismissed 58 (window holds code), 3 (graph edge, not a card stripe), 19 (legal line verbatim), 54 at an earlier pass (legend) · answered F1 (quotes inside JSON) · hero-review: in-thread · finish-review: in-thread

## Builder record
- Route: Hallmark 2.0.0, `custom` (direction.md), brand truth from fetched CSS. Scaffold `--custom`; tokens filled in `after/assets/tokens.css`; stamp first in `after/assets/page.css`.
- Hero first: **not done strictly.** The whole page was drafted before the first lint; the hero was reviewed on the full-page renders. Logged as a miss.
- sloplint `--render` runs: 1st 22 FAIL / 2 REFLEX / 6 WARN (scaffold placeholders read statically, a skip link with no focus style, a 98px overflow at 375 from a grid track without `minmax(0,1fr)`, 108 words in one window, the check slab read as hero text because it was a `<section>`, two malformed waivers). Fixed. Last run: **0 FAIL, 0 REFLEX, 0 WARN, 1 ANSWERED, 3 DISMISSED.**
- Hero review (in-thread, no subagent; prompt read and run against myself): **fix.** (1) The split hero, head left and a panel right, is the composition a model reaches for first; only the content is particular. Unresolved: kept because the panel is the product, recorded. (2) The headline is the site's own feature line; Casbin's "supports multiple authorization models" is close. Partial: it passes the swap test against the six captured peers only because of "model". (3) Mono density inside the slab. Unresolved, by design (code only).
- Finish review (in-thread): **fix.** About: OpenFGA as tuples and checks you can read. Remembered: the green slab flipping to `{"allowed":false}`. Seen before: the split hero; the dark "adopted by" band is the familiar trusted-by strip (unresolved; logos are white SVGs). Clean: nothing without a job. Carried: the idea reaches Quick start (Perform a Check marked in the slab green) and the Model section (dot-link chain), then stops: Works with your code and Built in the open are plain lists (unresolved). Copy: "Works with your code" would pass on a competitor's page (unresolved: the owner's heading). Resolved: copy button overlapping the code at 390; the model diagram unreadable at 390 (now a vertical chain in HTML). Idea line describes the page: yes; largest gap: the second half.

## Blind reader (self-review, not blind)
Masked render: wordmark replaced with "PRODUCT", name replaced in copy (`scratchpad/openfga-trial/masked/m-*.png`, outside the trial folder). Names offered: Permit.io, Cerbos, Okta, Open Policy Agent, Apache Casbin, Keycloak, OpenFGA.
1. "An open-source authorization engine where you write relationships between users and objects and ask it yes-or-no questions; for application developers. Next I would press Quick start."
2. OpenFGA: the `user:bob` editor `document:…` triple and `{"allowed":true}` are relationship-tuple vocabulary; OPA would show Rego, Casbin a PERM config; "CNCF Slack" narrows to OPA, Keycloak or OpenFGA. **Contaminated: the lead knew the answer.** Further giveaways below the fold: Okta and Auth0 among the logos, "Auth0 FGA Playground".
3. Believes: access is a stored relationship and you should be able to read your rules. Left out: a speed figure, testimonials, a demo booking, any illustration.
4. Eye: the green slab, then the head, then `{"allowed":true}`. Right order for a developer; a manager might want the head first.
5. Tomorrow: the answer flipping to false.
6. Habit: the split hero; the logo strip. Doubted fact: "GitHub | 6267" is a live count frozen at capture.
Second pass with the intent card: idea found in the first screen, in the named ordinary place (step 4 "Perform a Check" in the slab green) and in a place of the reader's choosing (the favicon/footer icon: two dots and links, unchanged equity). Never list: no decorative graph (yes), no invented number (yes, "milliseconds" kept as words), no eyebrow chip (yes, CNCF is a sentence with dates), no mono labels (yes; one place close: "Run the guide's check" is Archivo), no drawn terminal window (yes). Sanctioned exception: the slate band. Mistakes: none found. What the old site did better: brand recall (the dark page and the random dot grid), and the README / documentation links sat beside the Docker snippet.

## Task walk (Playwright script, not a person; `scratchpad/openfga-trial/js/walk.js`)
Task: "Is this for my per-object permissions, and how do I try it?"
| Where | What happened | Should have | Disposition |
| --- | --- | --- | --- |
| Keyboard, 1440 | Tab order: skip link, wordmark, 8 nav links, Quick start, GitHub, Direct Access guide, radio group, Copy, steps. Every stop had a 3px solid ring; the radio's ring shows on its label. Arrow key flips the answer to false. | same | pass |
| Skip link | Had no visible focus (sloplint 26a) | visible | fixed, rechecked |
| 320 and 390 | No horizontal scroll (scrollWidth equals width). Menu opens with 8 links. Tapping "a viewer" shows false. | same | pass |
| 375 overflow | Quick-start grid track overflowed by 98px | none | fixed with `minmax(0,1fr)`, rechecked |
| Small targets | 5 to 6 elements under 24px tall at 320/390: inline links in sentences (Direct Access guide, Install an SDK client, Configuration Language, legal links) | inline links are exempt in WCAG 2.5.8 | footer list links given padding; inline ones left |
| Scripting off, reduced motion | The check shows its first answer; the toggle still works (CSS); Copy button stays hidden; no motion exists | same | pass |
| Text at 200% | No horizontal scroll at 1440 | same | pass |
| Long label | A 60-character object name in the tuple wraps, no overflow at 390 | same | pass |
| Hero image blocked | Not applicable: no images in the hero | | n/a |
| Console | No errors from the page (Google Fonts reachable) | | pass |
| Links | All 13 openfga.dev targets return 200 (API 307 redirect, as on the live site); every other URL is copied from the live page; Ask AI points to the Project page's "Ask questions and give feedback" anchor (verified) because the kapa.ai widget cannot run from disk | | pass, note for owner |
| Code block at 390 | The model excerpt scrolls sideways inside its block | acceptable for code | noted |

## Four checks
1. **True:** pass. Every fact, name, logo and link traced to openfga.dev or its docs (list in `plan.md` and `summary.json`). The GitHub count "6267" is carried as found and is live data. The docs example's `user:bob`, `editor`, `document:meeting_notes.doc`, both answers and the false-case sentence are from the Direct Access guide; the true-case line "That relationship tuple exists." is mine, paraphrasing the guide.
2. **Particular:** self-review pass with contamination; a real blind read did not run.
3. **Decided:** largest choice: the green slab with a working check where art used to be. Missing typical element: hero illustration and feature-icon tiles. Self-review.
4. **Deep:** idea found in the named ordinary place (step 4) and the icon. Self-review.

## Accessibility and weight
Contrast pairs checked by sloplint's render tier (rule 40/41): pass. HTML 17 KB, CSS ~16 KB, assets 252 KB in all (logos lazy-loaded below the fold); fonts from Google Fonts not counted.

## What would most improve it
A real Playground capture (play.fga.dev was not reachable) or the owner's confirmation of the Direct Access model's DSL, so the slab could show the model lines and not only the guide's sentence about them.
