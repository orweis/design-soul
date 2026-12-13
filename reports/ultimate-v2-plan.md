# Plan: the next version of the Ultimate Design skill

**Status:** approved on 13 December 2026, with a four-site pilot and a second judge from another model family. Evidence for every claim is in `reports/ultimate-v2-research.md` (the research digest) and `reports/trial-round-6.md`.

## The problem in one paragraph

Round 6 produced the best copy and story of any round, and the highest scores for idea (7.9) and ending (7.5). The look is only "okay". The skill derives the page's **idea** from the subject with care, then leaves the **look** to the agent's defaults and to the live site's existing shell. Critics said this on all 18 pages: the idea is the page's own, but the type, palette and chrome are a familiar template. The skill also decides the visual design in words, builds once and looks once.

The fix is to give the look the same treatment the idea already gets: derive it from the subject, choose it by looking at rendered options, write it down as a system, and iterate on pixels more than once.

## What the audit found

1. **The skill dropped or overrode the source rules that govern the look.** Our own sources already had the answers:
   - Hallmark's grid and "no column leaves more than a fifth of a row empty" were omitted.
   - Design Soul's three first-screen studies were made optional.
   - Design Soul's type and colour sections (`space.md` §5–6) were omitted.
   - "The brand's own faces stay" overrode every instruction to choose type with a point of view. Twelve of 18 round-6 pages used system or default faces. The Wondel.ai round chose a display face on all 18.
   - Motion was banned outright, though Design Soul allows one scroll-tied moment at the peak.
2. **The Wondel.ai round was better finished because its leads wrote the visual system down first:** a spacing scale, a type ratio, where the accent may appear. Its display type was nearly twice as large (113 px against 66 px on the first screen), and its pages were shorter (5.8 screens against 7.9).
3. **Some round-6 faults were created by the skill itself:**
   - The "unanswered" opening state read as broken or loading on 7 pages.
   - The big number on a colour band became a habit on 7 pages.
   - The signature object repeated at the same size on 7 pages.
4. **The pages' best visual moments were mid-page.** Only three first screens were named as a best moment. On 10 pages the first screen had no single figure.

## What stays

These worked and are not to be touched:

- **"Choose by the middle frame"**, the signature object in three states, and the answered ending.
- **`list-pages.md`** for reference and list sites.
- **The honesty ladder**, including "if you show an answer, run it".
- **The one-action rule and the objection table** from the Wondel.ai skills.
- **The blind critique packet** and the revising rules.
- **The copy method.** No change.

## The new technique: derive the look, choose it by looking

A new stage sits between the idea and the build. It is the main change.

### Step A. Category audit

- Capture 6 to 10 peer sites' first screens.
- Record their fonts, grounds and layout habits.
- That list is the do-not-use list for this page. The skill's own two house looks go on it by name:
  - the dark developer-tool kit (heavy grotesk, mono eyebrow labels, code panel, pill buttons);
  - the data-journalism kit (big stat on a colour band).

This replaces the current sameness check, which compares only against a fixed list.

### Step B. Specimens

Collect 15 to 30 pieces of the subject's own visual material: its documents, lettering, diagrams, tools, interface, paperwork, place, archive, old pages. Examples of what this would have found in round 6:

- **Berkshire:** the typewritten letters and the plain annual-report tables.
- **Project Gutenberg:** the plain-text file header.
- **Cerbos and OPA:** policy files and decision logs.
- **LINGsCARS:** the ticket lettering and paisley.

### Step C. Design code

Turn each strong specimen into a rule that cites it.

| The specimen | Becomes |
|---|---|
| Lettering already on its objects | The type direction |
| A colour recurring in three or more of its images | A palette colour |
| A process or tool | A shape or a motion |
| A document format | The layout grammar |

Keep 5 to 8 rules. **This also resolves the "brand assets" conflict:** marks, art and brand colour are identity and stay. The live site's template habits (its default font stack, its card chrome) are not identity and may change.

### Step D. Three visual territories, rendered

- Write three directions that are far apart, one sentence each.
- Render each as one board at 1200 × 800: the real headline, the signature object in its opening state, the palette in use, one shape device, one image treatment.
- These are small HTML tiles, cheap to make.

### Step E. Choose by looking

A blind sub-agent compares the three boards with the peer screenshots, using these tests:

- **Logo swap:** put a competitor's name on the board. If it still works, it fails.
- **Provenance:** every element points to a specimen.
- **Thumbnail:** at 200 px wide it is still unlike the peers.
- **Squint:** one figure wins.

### Step F. The Look block

The chosen board is written into the brief as a system before any page code:

- **Spacing:** three tiers as tokens, used everywhere.
- **Type:** the faces and their roles; a display-to-body ratio of at least 6:1, or a stated calm stance where the object is the figure; three or four sizes per screen.
- **Grid:** twelve columns hung on two or three lines.
- **Enclosure:** one method. Default is no cards and no ruled rows.
- **Colour:** OKLCH, neutrals tinted toward the brand hue, and where the one saturated colour may appear.
- **Pictures:** one style line (medium, palette, light, texture) and one treatment for every image.

## Wow: one designed moment, chosen to survive a still

The skill gets a "boldness budget": **one** screen is designed to make someone stop, and everything else stays disciplined.

- **Choose from techniques that work in a screenshot:**
  - type as the picture, cropped by the edge;
  - art generated from the subject's own data;
  - colour as a single event;
  - an annotated figure;
  - type crossing an image;
  - small multiples.
- **The first screen is a poster.** The three first-screen studies become required. The signature object must be the heaviest mass in the squint. The opening state is drawn at full ink: never blank slots, grey grids or empty forms.
- **Two quick tests** from the OpenAI guide: delete the visual (if the page still works, the visual is too weak); hide the nav (if the brand disappears, the hierarchy is too weak).
- **The signature object changes scale or role each time it returns.** The rule "repeat the first screen at the same size" is removed.
- **The big-number colour band goes on the spent list.**
- **Motion is allowed again, narrowly:** one orchestrated load, one scroll-tied change at the peak, one hover that clarifies. Every motion must rest in a state that is itself a strong still, and all of it switches off under reduced motion.

## Finesse: rules, a length cap and a finish pass

- **Holes rule:** no column leaves more than a fifth of a row empty; every large gap sits beside the figure it frames.
- **Length cap:** six to eight sections. Merge objections instead of adding frames.
- **Hierarchy inside groups:** any row of three or more gets a lead item unless the items are true peers. The beat table gets its Emptiness and View columns back.
- **Pictures:**
  - the product shown at a readable size, using Hallmark's capture script;
  - kept generated art retouched or dropped when faulty;
  - drawn icons in place of emoji that are not identity.
- **A finish pass after the last revision**, by a fresh agent that has not seen the page, using Hallmark's finish review plus a checklist: collisions, truncation, headline breaks, labels under 13 px, optical alignment, balanced headings, tabular figures. Then one lint run. With tokens in place, the spacing warnings that ten leads dismissed as noise become real signal.

## Graphics and decoration: every section, one family

Added after a second round of research (digest sections 6 and 7). A look at eight round-6 pages found about 16 of 70 sections with no graphic and 11 with a generic one. The working graphics were almost all tables, charts and code. No page had section marks, marginalia, shaped edges or ornament, and the skill's own wording discouraged them: its rules on pictures and decoration read as bans.

### A graphic that works with each section

- **A Picture column in the plan.** Each section names its claim, its job, the kind of graphic the job calls for, and what the graphic says that the words do not. A blank needs a written reason. At most one section in five is text only.
- **The job picks the kind:** an annotated capture to prove, a labelled diagram to explain, an artefact or real screen to show the thing, a comparison for scale, a chart for change, a portrait for a person.
- **Variety rule:** no single graphic form in more than 40% of sections.
- **Real artefacts join the palette:** covers, scans, saved pages, documents, photographs of people and places the organisation has published.
- **Tests by looking:** caption swap, cover the text then cover the picture, labels inside the drawing, only one of picture and headline large.
- **Lost-character check:** list every graphic on the live page and in earlier rounds; keep each or name its replacement.

### A decorative system derived from the subject

- **The rule:** decorate the page's real structure (numbering, boundaries, the main action, the data). Never build structure to carry decoration.
- **An Ornament block in the brief,** beside the Look block: one generator, three to five devices, each citing the specimen it comes from and the structural job it does.
- **A device from the subject, used in a changed role, is wanted.** Only untraced garnish is banned: blobs, orbs, sparkles, dot fields, stock icons, waves. The ban on numbered steps becomes "numbering in the subject's own format".
- **Budget and rhythm:** one or two devices per section; the motif at three sizes across the page; rich sections alternate with quiet ones; nothing behind reading text, data or form fields.
- **Hand-overs:** each section boundary is designed: a crossing element, a shaped edge, a colour hand-over, or one line that runs the page.
- **Tests:** removal, competitor swap, trace to its source.

### Counted by the critics

The look critique counts sections with no graphic, sections with a generic graphic, and devices with no source. More than one bare section in five fails the page.

## Process: look more than once

| Today | Proposed |
|---|---|
| Build once, one outside critique, one revision | Three critiques, each with a different job |
| – | **Round 1, structure:** idea, sequence, ending (today's critique) |
| – | **Round 2, look:** figure, space, grouping, the wow screen, likeness to peers |
| – | **Round 3, finish:** the fresh-agent finish pass |
| The last version ships | Every round is kept. A revision ships only if a blind pairwise comparison prefers it to the version before |

The research describes 5 to 15 rounds. Three is a cost-aware start, and the pilot will show whether a fourth pays.

## Judging: compare, don't only score

- **Pairwise comparison, both orders.** Each new page is compared blind against the same site's round-6 page and against the live page. An inconsistent verdict counts as a tie. This is more reliable than our 1 to 10 scores, which cluster at 7.
- **Keep the 13 scores** so rounds stay comparable.
- **Tell critics the "Unofficial design concept" line is required,** so it stops costing finish points.
- **Anchor the critics** with two scored example reviews, one strong and one weak, drawn from sites outside the test set.
- **Your eye is the real test.** The review page gets a blind pick mode: two versions side by side, unlabelled, and you click the better one. Ten minutes covers all 18 sites and tells us whether critic scores track your judgment.
- **Optional: a judge from another model family.** We have OpenAI access for images already. Using it as a second judge would send our screenshots to OpenAI, so it needs your go-ahead.

## Skill housekeeping from round 6

- **Examples:** replace the worked examples in `core.md` with ones from sites outside the test set. Five leads found their best idea pre-used.
- **Dated numbers:** state the rule once, in step 1: a changing number carries its date in a caption, and that is not a "read on" note.
- **Peak placement:** the critic wins on placement; the 50 to 75% rule becomes a default.
- **When "run it" is impossible** in the sandbox: label the answer "Example" and say so in the summary.
- **Lint:** runs are counted per stage, not per page: one after the build, one after the finish pass.
- **Summaries:** leads write `summary.md` in a form the Write tool accepts, so no lead needs the shell route.

## How the skill would be restructured

A rewrite of the structure, keeping the story half almost as it is.

| File | Change |
|---|---|
| `SKILL.md` | New step order: material → position → idea → **look** → plan → build → three critiques → finish |
| `references/core.md` | New examples; peak warning; signature changes scale; opening state at full ink |
| `references/look.md` | **New.** Steps A to F above, the tests, the typeface sources |
| `references/wow.md` | **New.** The still-proof techniques, the poster first screen, the narrow motion rules |
| `references/craft.md` | **New.** The Look block template, holes rule, grouping rules, finish checklist |
| `references/graphics.md` | **New.** The per-section graphic method, the job table, the tests |
| `references/ornament.md` | **New.** Deriving the decorative system, the catalogue, the budget, hand-overs |
| `references/process.md` | Three critiques, keep-if-better, the finish pass |
| `references/skills-map.md` | Restore the omitted source sections; add the new outside sources |
| `references/list-pages.md`, `honesty.md`, `middle.md` | Small edits only |

## Order of work

1. **Write the new skill files** (look, wow, craft; edits to the rest).
2. **Update the briefs:** the lead brief, the three critic briefs, the pairwise judge brief.
3. **Pilot on four sites,** chosen to cover the hard cases:
   - Cerbos (the dark developer-tool look);
   - Berkshire (weakest, a list page);
   - LINGsCARS (weakest, a loud brand);
   - Okta (already an 8: can it still improve?).
4. **Check the pilot:** blind pairwise against round 6, the 13 scores, and your own blind pick.
5. **Fix what the pilot shows,** then run all 18 sites as round 7.
6. **Report and update the review page,** including the blind pick mode.

## What success looks like

- The new page wins the blind pairwise comparison against its round-6 page on at least 13 of 18 sites.
- Wow effect averages 7.5 or more (6.9 now); empty space, grouping and finish reach 6.8 or more (about 6.0 now).
- Critics call the shell a familiar template on at most 5 pages (18 now).
- No two pages in the same category share a first-screen composition.
- Idea, ending and cohesion do not fall.
- You prefer the new page on most sites in your own blind pick.

## Risks and costs

- **Cost.** Three territory boards, three critiques and pairwise judging roughly double the work per site. The pilot keeps the first spend to four sites.
- **Distinct can mean worse.** A stronger look can fight the brand or hurt reading. The Keep list, the honesty rules and the keep-if-better gate are the guard.
- **Critics are still models from one family** looking at stills. Pairwise judging and your blind pick reduce this; they do not remove it.
- **Thin evidence in places.** The gains from divergent variants and from generated imagery rest on practitioner reports. The pilot is the test.

## Decisions for you

1. **Go-ahead** to write the new skill and run the four-site pilot.
2. **The pilot sites:** the four above, or your own choice.
3. **A second judge from another model family:** yes or no to sending screenshots to OpenAI for judging.
