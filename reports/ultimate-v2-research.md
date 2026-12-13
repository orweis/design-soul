# Research digest for the next version of the Ultimate Design skill

Five research agents ran on 13 December 2026: four searched the web, one audited our own material. This file keeps what they found, with links, so the plan in `reports/ultimate-v2-plan.md` can cite it. Web content was read as data. Items the agents could not open or verify are marked.

## 1. Audit of round 6 against our own sources

The agent read all 18 round-6 final reviews, the ultimate skill, the source skills, the capture readings and the CSS of all 54 pages from rounds 3, 5 and 6.

### Faults the critics named

| # | Fault | Pages (of 18) |
|---|---|---|
| F1 | Dead gaps: half a row empty, a column that "ran out" | 11 |
| F2 | First screen has no single figure; the signature object loses in the squint | 10 |
| F3 | The "unanswered" opening state reads as broken or loading | 7 |
| F4 | Flat hierarchy: rows of false equals, middle frames with no figure | 18 |
| F5 | Boxes, rules and bands doing the job of distance | 15 |
| F6 | Too many left edges (4 to 7 in the worst frame) | 17 |
| F7 | A familiar shell around the idea: type, palette, chrome | 18 |
| F8 | The skill's own peak has become a habit: big number or pull quote on a colour band | 7 |
| F9 | The signature object repeats at the same size instead of changing | 7 |
| F10 | Pictures: product absent or tiny, stickers, a second drawing hand | 14 |
| F11 | Detail finish: collisions, truncation, bad wraps, tiny labels | 18 |

Critics named the shell as familiar, never the idea. Nine pages wear the dark developer-tool kit, six the data-journalism kit, two an editorial serif look, one a broker layout. Each page's best visual moment was almost always a mid-page peak built from data or one giant word. Only three first screens were named as a best moment.

### What the sources already said, and what the ultimate skill did with it

| Fault | Source rule | Ultimate skill today |
|---|---|---|
| F1 | Hallmark `layout.md` §3–4: no column leaves more than a fifth of a row empty. `review-finish.md`: an empty half outranks every detail finding | Omitted |
| F2 | Design Soul `space.md` §1: three studies of the first screen. `pictures.md`: "if both are large, they fight". top-design: display to body 10:1 | Studies made optional. "Five to eight is enough" was read as a ceiling: 15 of 18 pages are under 5:1 |
| F3 | `pictures.md`: "show a state, not a screen". Impeccable: the first viewport is a thesis | Caused by the skill: the opening state is "pending" with no rule that it must look full |
| F4 | `space.md` §2 and §4. refactoring-ui §7: vary treatment in lists. Hallmark `layout.md` §4 | Partly passed on. Six leads opened neither Wondel.ai skill |
| F5 | `space.md` §2: boxes are the last resort. Hallmark `craft.md` §3. Impeccable: "cards are the lazy container" | Passed on, not followed: 29 ruled rows a page against 12 in round 5 |
| F6 | `space.md` §3. Hallmark `layout.md` §1: twelve columns so left edges line up | The grid is omitted |
| F7 | Hallmark `direction.md`: "set aside the page you would make anyway". `fonts.md`. Impeccable `new-work.md` §4: "commit the world". `space.md` §5–6. `idea.md`: "the category's uniform" | Omitted, and overridden by "the brand's own faces stay". 12 of 18 pages used system or default faces. Round 5 chose a display face on 18 of 18 |
| F8 | `score.md` §2 warns that the one enormous word became a habit. Impeccable refuses the "hero-metric template" | Watered down: `core.md` lists "the one number alone" as a peak with no warning |
| F9 | `idea.md`: a motif counts "in a different role". `space.md` §7: let things cross | Overridden by "repeat the first screen's composition at the same size" |
| F10 | `pictures.md`: "at a size where it can be read". Hallmark `imagery.md` §4: capture the product | "Readable size" dropped. The Keep rule preserved old generated art and emoji |
| F11 | Hallmark `craft.md` and its fresh-context `review-finish.md`. Impeccable `typeset.md`: optical alignment | Only "run the lint once" survives. Ten leads dismissed 45 to 100 spacing warnings each as noise |
| Motion | `score.md` §5: one pinned or scroll-tied sequence at most, at the peak. Impeccable `animate.md` | Overridden by "scroll-driven pinning: never" |

### Why round 5 led on space and finish, and round 3 on grouping

- **Round 5 leads wrote the visual system down** before building: a spacing scale, a display-to-body ratio, where the accent may appear, where shadows may appear (for example Okta's `wondelai-5/docs/DESIGN.md`). The round-6 brief has no such block.
- **Bigger, chosen type.** Display to body was 6.8 in round 5 against 3.9 in round 6. The largest first-screen text was 113 px against 66 px.
- **Shorter pages.** Round 5 averaged 5.8 screens; round 6 averaged 7.9. More middle frames means more holes.
- **Round 3 treated space as a core aim.** Its beat table had Emptiness and View columns, which `core.md` dropped.

| Measure | R3 | R5 | R6 |
|---|---|---|---|
| Boxes per screen | 0.48 | 1.23 | 1.23 |
| Type sizes per page | 11.2 | 14.4 | 14.9 |
| Spacing declarations that use tokens | 52% | 19% | 11% |
| Ruled rows per page | – | 12 | 29 |

Limits of the audit: the CSS parse is heuristic; one round-5 design document was read in full and the rest searched; the agent did not view screenshots.

## 2. A visual language that belongs to one subject

No studio publishes one method. The recurring parts, put together:

1. **Perception brief.** What should a first-time visitor believe? Every adjective must be falsifiable by a picture ("foundry-stamped" is, "premium" is not). Include a list of wrong directions.
2. **Category audit.** Screenshot 6 to 10 peer sites; record their fonts, grounds and layout habits. That is the do-not-use list. Our own default goes on it.
3. **Mine the subject's own material.** 15 to 30 specimens: its documents, lettering, signage, tools, place, archive, paperwork, diagrams.
4. **Extract "design code".** Each strong specimen becomes a rule that cites it: lettering sets the type direction; a colour that recurs in three or more of its photos joins the palette; a process becomes a shape; a document format becomes the layout grammar.
5. **Three territories, far apart,** each one sentence ("the site as its own ledger"), from archive, from material or process, from place or people.
6. **Render each as one composed board** with the real headline, the palette in use, one shape device, one image treatment and a piece of the layout.
7. **Choose by looking.** Logo-swap test: put a competitor's name on the board; if it still works, it fails. Provenance test: every element points to a specimen. Thumbnail test: at 200 px wide it is still different from the peers.
8. **Systematise** the chosen board into tokens, then build.

Sources:
- Brand strategy into visual direction: https://smashingmagazine.com/2026/07/how-turn-brand-strategy-into-visual-direction/
- Typeface from the subject's own lettering (Pentagram): https://pentagram.com/work/folger-shakespeare-library and https://www.pentagram.com/work/art-institute-of-chicago
- Palette from photographs of the place: https://blog.adobe.com/en/publish/2019/02/20/color-of-place-julieanne-kosts-color-palettes-from-around-the-world
- Concept taken literally, type first, motion explains the idea (Obys): https://tympanus.net/codrops/2026/05/14/designing-ourselves-the-new-obys-identity-and-website/
- Stylescape, not moodboard: https://weeklysop.substack.com/p/stylescapes-visual-direction-before
- Art-directed pages: https://zeldman.com/2008/06/19/art-direction-on-the-web/
- Variable axes as voice (Fraunces): https://design.google/library/wonky-goofy-fraunces-typeface/

Free typefaces with a clear voice: Fraunces, Big Shoulders, Syne, Bricolage Grotesque, Young Serif (Google Fonts); Karrik, Ouroboros, Basteleur, Le Murmure (Velvetyne); Collletttivo; Fontshare's Zodiak, Boska, Erode, Gambetta (ITF licence, check per font). Fonts In Use (https://fontsinuse.com) shows what peers already use. The tests in step 7 are the agent's synthesis, not from one source.

## 3. Wow and finesse techniques

Critics see stills, so a wow technique must work as a still.

**Works in a still:**
1. Type as the picture: one word or number at 60 to 120% of the viewport width, cropped by an edge.
2. One dominant figure per screen, 3 to 5 times the next element.
3. Art generated from the subject's own data (SVG or canvas drawn once, seeded).
4. Colour as an event: tinted neutrals everywhere, one saturated field on one or two screens.
5. Annotated figure: leader lines and small notes on a diagram or screenshot.
6. Overlap: type crossing the edge of an image or plate.
7. One picture treatment for every image (duotone, grain, one crop ratio).
8. Small multiples: dozens of tiny consistent marks.
9. A sticky graphic whose resting frame is the most telling one (https://pudding.cool/process/scrollytelling-sticky/).

**Only in motion** (a bonus; each needs a resting state that is itself a strong still): CSS scroll-driven reveals (https://tympanus.net/codrops/2024/01/17/a-practical-introduction-to-scroll-driven-animations-with-css-scroll-and-view), view transitions, kinetic variable type, canvas fields.

**Finesse checklist** (sources: https://practicaltypography.com/summary-of-key-rules.html, https://vercel.com/design/guidelines, https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl, https://www.joshwcomeau.com/css/designing-shadows, https://webkit.org/blog/16547/better-typography-with-text-wrap-pretty/):
- Body 16 to 20 px, measure 45 to 90 characters, line height falling as size grows (about 1.5 body, 0.9 to 1.05 display).
- Display tracking −0.02 to −0.04 em; capitals +0.05 to +0.12 em.
- `text-wrap: balance` on headings, `pretty` on paragraphs; tabular figures in columns; curly quotes; non-breaking space before units.
- Three or four type sizes on a ratio per screen; at most two or three vertical alignment lines per screen.
- Spacing on a 4 or 8 px base; space between groups at least twice the space inside; remove any border that only separates.
- Every large gap sits beside the dominant figure.
- OKLCH colours; neutrals tinted toward the brand hue; borders and shadows tinted on coloured grounds.
- One light source; shadows in two layers; two or three radius values, nested radii concentric.
- One image ratio family and one treatment.
- Focus rings visible; animate only transform and opacity; interface motion under 300 ms, ease-out.

Not verified: Awwwards jury comments on "wow" (none found); some exact motion values.

## 4. Other agent design skills

| Source | What to take |
|---|---|
| Anthropic `frontend-design` (https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Root the design in the subject's materials and vernacular. Write a visual plan before code (4 to 6 named colours, type roles, a wireframe per section), then rewrite anything generic. "Spend your boldness in one place." Its cliché list names near-black with an acid accent, eyebrow labels and "→" links |
| OpenAI frontend guides (https://developers.openai.com/api/docs/guides/frontend-prompt) | First viewport as a poster with one dominant edge-to-edge visual. Two tests: delete the visual (if the page still works, it is too weak); hide the nav (if the brand disappears, hierarchy is too weak). Default to no cards. Two or three deliberate motions |
| Emil Kowalski's skills (https://github.com/emilkowalski/skills) and `design-motion-principles` (https://github.com/kylezantos/design-motion-principles, MIT) | Name a motion's purpose first. Ease-out, under 300 ms. Entrances from opacity, a small offset and a slight blur. `clip-path` wipes for the signature reveal. A "motion slop" list |
| Taste Skill v2 (https://github.com/Leonxlnx/taste-skill, MIT) | Hero takes the whole first screen; 60 to 80 words a screen; show real product UI. About 40% bans |
| Vercel Web Interface Guidelines (https://github.com/vercel-labs/web-interface-guidelines) | The finish checklist above |

Judged thin: ui-ux-pro-max (a lookup that steers to templates), awesome-design-md collections, the older Anthropic cookbook prompt. Not opened: leaked vendor system prompts. The sources disagree on eyebrow labels and on scroll effects.

## 5. Process and judging

- **A separate critic that looks at the rendered page, over many rounds,** is the best-evidenced gain. Anthropic's generator and evaluator write-up describes 5 to 15 rounds, a generator allowed to change direction, and scores that plateau, with a middle round sometimes the best: keep every round and pick the best. https://www.anthropic.com/engineering/harness-design-long-running-apps
- **The rubric's wording steers the generator** before any feedback arrives (same source).
- **Keep a revision only if it improved** (https://arxiv.org/html/2510.11498v1). Unaided self-revision is weak (https://arxiv.org/abs/2403.03163).
- **Diverge, then choose by looking:** several variants from different reference anchors, shown side by side. Practitioner evidence only.
- **Pairwise judging with the order swapped;** count an inconsistent verdict as a tie. Position bias is large (https://arxiv.org/pdf/2605.20731).
- **A judge from a different model family** reduces self-preference (https://arxiv.org/pdf/2604.11589, shown for captioning, not design).
- **Anchor critics with scored example critiques** (https://arxiv.org/abs/2407.08850).
- **Limits:** model judges agree with people only moderately, and trained designers disagree with each other. Use judges as a filter and leave the final "wow" call to a person.
- **Imagery:** write a short style sheet (palette, light, medium, texture), reuse the first approved image as a style reference, and unify mixed sources with grain or duotone. Evidence is vendor guides only.

Several papers were read at abstract level only; their exact figures are unverified.
