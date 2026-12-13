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

## 6. Graphics that work with the content

Three more agents ran after the plan was first written: two searched the web, one looked at the round-6 screenshots section by section.

### What our own pages show (8 round-6 pages viewed, about 70 sections)

- About 16 sections have no graphic, and about 11 have a generic one.
- The graphics that do work are almost all tables, charts and code. Photographs, illustration and real artefacts are close to absent.
- One form is overused: Okta's directory table fills 4 of 8 sections; Archive's bars fill 6.
- **Best examples:** Gutenberg's number line with real covers hung at their numbers; round 3 Archive's 14-digit Wayback timestamps used as marginalia (lost in round 6); LINGsCARS' one ruler for every deal; Berkshire's dashed bar for the letter still to be written; Cerbos' grid with `file:line` cells.
- **Worst examples:** Permit's second-style cartoon and its gate image with fake runes; Cerbos' shield clipped in the margin; Archive's unreadable 36 px thumbnails; Okta's dot field reading as a flat slab.
- **Lost richness:** the live Cerbos flow diagram and icon set; Okta's photograph and round 5's numbered question list; round 3 Phean's four-times-of-day picture sequence; Archive's large thumbnails.
- **Absent on every page:** section marks, marginalia, shaped edges, textures (except LINGsCARS' paisley), ornaments, a small symbol per section.
- **The skill discourages all of this.** Its rules read as bans: "a picture that is neither is a sticker", "the one picture only this subject could have" (one a page, not one a section), "nothing is placed in it later because it looked bare", "a mark stamped on every section is a decoration", "at most one authored moment", and a ban on numbered steps. No rule asks for a picture per section, and there is no vocabulary of permitted embellishment.

### A per-section method for graphics

1. Name the section's claim in one sentence.
2. Name its job; the job picks the kind of graphic.
3. Split the work: the picture says what the words do not. Reject a picture that repeats the text or is unrelated to it.
4. List the copy's concrete nouns; at least one object in the picture belongs only to this subject.
5. Find the visual idea: juxtapose, substitute, shift scale, or make the literal strange. Two or three thumbnails; keep the one readable in two seconds.
6. Check it against the page's family rules (palette, stroke, light, grain, the recurring motif).
7. Compose with the type: a shared alignment line, labels inside the drawing, only one of picture and headline large.
8. Annotate: the label or number that turns the picture into evidence.

| The section's job | Graphic | Fails when |
|---|---|---|
| Prove | Annotated product capture with real data and a callout | Cropped to chrome, fake data, too small to read |
| Explain a mechanism | Diagram with labels inside | Unlabelled arrows, generic icons, no focus |
| Show the thing | Artefact photo, precise render, real screen | Stock shot, thing too small |
| Show scale | Comparison with a known object, unit chart | No reference, number never stated |
| Show change | Chart, small multiples, before and after | Legend instead of direct labels, no "so what" |
| Show a person | Documentary portrait, or the page's character doing the task | Generic smiling person |
| Set mood or identity | Conceptual or typographic illustration, data art, texture | It would fit any company's page |

**Tests on a screenshot:** caption swap (would it fit a competitor's page?); cover the text, then cover the picture (each must leave something missing); noun check; family squint; labels inside; two-second read; one of picture and headline dominates; no clichés (lightbulbs, rockets, shields, handshakes, glowing networks).

**For generated images:** a concept sentence ("X shown as Y so the reader sees Z"), three to five objects from the copy's nouns, the family constraints, where the space for type is, and what must be absent. Then caption the result in one line: if the caption could be written without reading the section, regenerate.

Sources: https://longreads.com/2017/06/14/the-smashing-things-together-approach-to-editorial-illustration/ ; https://data.europa.eu/apps/data-visualisation-guide/direct-labelling ; https://www.ibm.com/design/language/illustration/line-style/design/ ; https://www.cloudflare.com/brand/illustration/ ; https://cacm.acm.org/research/design-principles-for-visual-communication . McCloud's word and picture categories and Tufte's integration principle were read through secondary summaries. The steps and tests are a synthesis; much is craft wisdom.

## 7. Decoration that belongs to the subject

**The governing rule** is Owen Jones, *The Grammar of Ornament* (1856): "Construction should be decorated. Decoration should never be purposely constructed" (proposition 5); nothing could be removed and leave the design as good (6); every ornament is traced to its root (11). On a page, construction is the real structure: grid, section order, numbering, data. https://www.readingdesign.org/grammar-of-ornament

**Brand device systems** show the pattern: one generator, many outputs, written rules (MIT Media Lab's 7 × 7 grid; AVI-SPL's arrows cut from its mark; John Lewis's lines from a 1960s pattern).

**Deriving the vocabulary:**
1. Inventory the subject's artefacts: tools, documents, materials, notation, history, place. About 15 candidates.
2. For each: do people in this field actually look at it? Does it have a structural job (numbering, measuring, separating, stamping)? Can it be reduced to line and geometry? Would a competitor have it too? If so, go to the specific case.
3. Pick one generator: a unit, a stroke weight, a corner or a notation that every device is built from.
4. Give each device a job: the record format becomes section numbering; the separator becomes the divider; the stamp becomes the mark on the action and the colophon; the material becomes the texture.
5. Write the usage rules.

**Catalogue** (each with the generic version to avoid and a CSS or SVG method):

| Group | Devices |
|---|---|
| Openers | Section number in the subject's format (CSS counters); running head in its notation; drop cap for long text (`initial-letter`) |
| Dividers | The subject's rule: ledger double rule, perforation, dimension line (`repeating-linear-gradient`, SVG markers); a dinkus drawn from the mark; a shaped edge in the object's profile (`clip-path`) |
| Edges and frames | Ticket or stamp edge (`mask` with radial gradients); crop or registration marks; a frame from the logo's geometry |
| Backgrounds | The subject's grid (SVG `pattern`); hatching; material grain (`feTurbulence`, low opacity); the mark at giant scale, cropped |
| Margins | Marginalia holding real metadata (timestamps, coordinates, revisions); leader lines to a real part of a figure |
| Typography | The trade's notation set as the trade sets it; an underline echoing the device |
| Lists and tables | Ledger rules, leader dots; markers in the subject's symbols |
| Controls | A stamp or tag shape on the one main action; a focus ring in the device's style |
| Footer | A colophon; an edition or folio line |
| Motion | A line that draws on scroll where it means a path or measure; a hover that reveals data |

**Cohesion rules** (craft): one generator; three to five devices; one or two per section; one stroke weight and one or two ornament inks; the motif at three sizes (giant in the hero or close, medium as divider or frame, small as bullet or focus ring); rich sections alternate with quiet ones; no texture behind reading text, data or form fields; decoration is hidden from screen readers.

**Hand-overs between sections:** an element that crosses the boundary; a shaped edge; the lower band of one section taking the next one's ground; one line running the page with a node per section; a "continued" folio.

**Tests:** removal (does the section lose information or identity?); competitor swap; trace to root; does it sit on a structural moment; is it built from the generator; squint (hierarchy still reads); nothing untraced (blobs, orbs, sparkles, dot fields, stock icons, waves).

The theory and CSS methods are sourced; the budget, rhythm and tests are synthesis.
