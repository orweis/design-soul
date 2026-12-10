# Review: Apache Casbin concept (stage 6 gate + stage 7)

**Every reader below is the lead in the same context (no Agent/Task tool in this session). Nothing here is blind.** The read-back is the step most damaged by this; its results are reported as self-review and must not be read as a pass.

## Unofficial concept: soul statement in four lines
- **Who:** a backend developer about to hand-write role checks in Go/Java/Node/Python/PHP/.NET/Rust (tier 2, inferred-high).
- **Job:** decide who may do what, and change it later without rewriting code (tier 2, inferred-high).
- **One detail:** a complete ACL model is four bracketed sections and four lines (tier 2, observed).
- **Claim:** the access-control model is a file you edit (tier 2, observed as the site's own sentence; as a *differentiating belief*: hypothesis).

## First-screen gate (stage 6, self-review, on `after/after-desktop-fold.png`, `after-mobile-fold.png`, `.hallmark/shots/`)
- Five-second read: "an authorization library whose models are config files; Get Started or try the editor." Self-read, so it cannot fail; not evidence.
- Swap test: with the name covered, OPA (Rego, no sections), OpenFGA (DSL `type user`), Cerbos (YAML) could not use the first screen unchanged; the `[request_definition]` syntax is Casbin's own. Pass (self).
- Head, sentence and main action visible at 1280×800 (sloplint 44b: no finding) and in the first screen at 390 (the whole model file also fits at 390×844). Pass, measured.
- Generated baseline: no gradient, no glowing code card, no "made simple", no logo marquee in hero. Pass (self).
- Built page-at-once rather than hero-then-rest (Hallmark asks for the hero stage lint and hero review before the rest). The hero-stage lint did run first on the built file; the hero review in fresh context did not run. Miss.

## Blind reader (self-read on masked renders; not blind)
Renders: `readback/masked-1440-fold.png`, `masked-390-fold.png`, `masked-1440-full.png` (name text replaced with "[Name]", mark hidden). Name list given (shuffled): Cerbos, OpenFGA, Permit.io, Apache Casbin, Keycloak, Open Policy Agent, Okta.
1. "An open-source authorization library for developers whose access-control models are written as small config files; next I'd open Get Started or the online editor."
2. Picked: **Apache Casbin**, from `[request_definition]` / `r = sub, obj, act` and the 34-logo "Who's using" section. Contaminated: the reader wrote the page.
3. Believes the model belongs in a file; left out: an illustration, a feature-tile row, an AI-agent banner, a pricing/contact-sales path.
4. Eye: headline → the file's purple heads → the filled button. Right order for this audience (self).
5. Tomorrow: the purple bracketed section names.
6. Habit/machine: the two-column head blocks (h2 left, paragraph right) repeat in five sections; that is a template rhythm. Doubted facts: none (all traced, see True).
Second pass (with intent.md): idea found in the first screen, in the 404 (named in advance: the four section heads as the 404's way back into the docs), and in the editor section's head ("For RBAC, add a role section"). Never-list refusals visible: flat paper hero, no clip art, labels in the sans, logos head is the site's question, no invented proof. Compared with the current site, the old one did better at: an immediately visible logo strip in the first screen (reassurance for evaluators), a theme toggle and search box, and the language dropdown in the nav.

## Task walk (script-driven Playwright, `casbin-k7q/walk.js`; the lead ran it, so it is not independent)
Task in the visitor's words: "I want to see how Casbin models permissions and get to the getting-started guide."
| Where | What happened | Should have |
| --- | --- | --- |
| Keyboard, 1440 | Tab order: skip link, wordmark, 8 nav links, 中文, GitHub, Discord, Get Started (14th stop). Every stop shows a 2px solid #443d80 outline instantly. | Fine. Skip link reaches main. |
| 390 touch | Head, sentence, both 48px actions and the whole model file in the first screen. Nav wraps to two rows (8 links), GitHub/Discord/中文 hidden in nav on phones and reachable in the footer. | Acceptable; phone nav costs ~60px. |
| 320 | `scrollWidth` 320: no horizontal scroll. | — |
| 200% text, images blocked, reduced motion (390) | No overflow (`scrollWidth` 390). Wordmark image shows a broken-image glyph with empty alt; name text stays. No motion exists to reduce. | Acceptable; glyph is the browser's. |
| Dark preference | Tokens swap; logo band keeps its own light ground so captured logos stay legible. Checked by screenshot. | — |
| Console | No errors, no failed requests (fonts load from Google Fonts). | — |
| Links | 135 anchors, none empty or `#`. All hrefs copied from the live page; none were followed live (the editor host is blocked here). | Following links: not done. Miss. |
Lost wiring (concept on disk): Algolia search box, the dark-mode toggle button (replaced by system preference), the Docs and ASF dropdown menus (their links moved to the footer: Models, Storage, Adapters, API, IDE plugins, Start Contributing; Foundation, License, Events, Privacy, Security, Sponsorship, Thanks, Code of Conduct), the 17-language dropdown (moved to a footer row).

## The four checks
- **True** (self-check, line by line against `before/before-text.txt`, `captures/subject/*-text.txt` and the downloaded home HTML): every name, count (20.5k … 258), logo, alt text and link is from casbin.apache.org; the hero model and matcher line-split are from How It Works; "For RBAC, add a [role_definition] section" from Model Syntax; the model list from Supported Models; the editor image is the site's own preview asset, cropped. Pass (self), no fact invented. Caveat: the editor image is the site's preview, not a live capture (editor.casbin.org blocked).
- **Particular:** self-read picked Casbin. Not a valid test. **Not run blind.**
- **Decided:** largest choice = the config file set at ~30px beside the head; absent typical element = feature tiles/illustrations. Self.
- **Deep:** idea present in the 404 (prepared in advance) and the editor section head. Self.

## Builder (Hallmark 2.0.0, custom)
Final sloplint `index.html --render`: **0 FAIL, 0 REFLEX, 0 WARN**, 1 WAIVED (42, chrome copied from the live site), 1 DISMISSED (F4: the check read the outline button's `:hover` fill), 2 NOTE (58: 572 words on the page, 196 words in the footer window at 1440). The 58 findings report as NOTE only because the stamp declares `copy: verbatim` (the ASF incubation and trademark text must stay word for word). Without it, 58 is a FAIL in the footer window and a WARN on page length; this is a real budget overrun, recorded as a miss. `404.html`: 0 FAIL (F23 description added). Hallmark's finish review in fresh context: **not run** (no subagents); the lead's own word would be `fix` (logo sizes uneven because several captured files carry their own padding: VMware, IBM, Sphereon, HPE).

## Sorted findings and dispositions
1. Broken fact: none found (self).
2. Blocked task: none; lost wiring listed above (search, toggle) is a regression against the live site.
3. Read-back: not testable blind. Miss.
4. Craft: repeated head/paragraph rhythm across five sections (kept, not fixed: one send-back budget spent on nav and footer wiring); uneven logo optical sizes (partly fixed by fixing every logo box to 140×52 contain); the hero leaves ~140px of paper below the notes at 1440×900 (79 did not fire).
5. Preference: the file in a slab face rather than a monospace may bother developers who copy it; recorded as the sanctioned exception.

## Detail pass (finish.md, self)
Curly apostrophe in "Who’s"; no em dashes on the page except inside verbatim legal text (none present); title and description kept from the live site; favicon kept; 404 exists; selection colour from base.css; numerals tabular in the implementations table and footer stars. Share card (og:image): absent, as on the source capture. Miss noted.

## Deal log
`design-soul/ledger.json` (this folder only; the shared ledger lives outside the folder and was not written). Hallmark log: `after/.hallmark/log.json`.
