# Design Soul implementation plan

Design Soul is a creative-direction skill. It runs a design commission the way a small studio would: a lead who holds the idea from the first question to the last pixel, specialists who research, explore and criticise in separate contexts, and a builder who owns the files. Hallmark and Impeccable are the builders when they are installed. The aim is work with a point of view that a stranger can find on the page.

The skill is at `skills/design-soul/`. This plan records how it is meant to work, what has been built and what is still unproven.

- [Key thinking: what the skill has to capture](reports/key-thinking.md)
- [Field guide to the 200 sources and their disagreements](reports/Design%20soul%20field%20guide.md)
- [Design judgment and art direction](reports/design-judgment.md)
- [Worked example of a commission](reports/mending-table-example.md), written before this method and due to be redone under it
- [Research review and first addendum](research_notes/Design%20soul%20field%20guide/research-addendum.md)
- [How working designers do it](research_notes/augment/designer-practice.md) and [the current moment and machine-made tells](research_notes/augment/zeitgeist-and-slop.md)
- [Independent review of this plan and the response to it](reports/plan-review.md)

## What changed, and why

The first plan stopped at a brief and a handoff. The second extended the run to nine stages and twelve agent roles. An [independent review](reports/plan-review.md) found that version over-built, checked on paper by its own author, in conflict with how both builders guard their own direction step, and likely to converge on a house style of its own. This third version is the response. The review's findings and what was done about each are recorded in that file.

| Earlier | Now | Why |
| --- | --- | --- |
| The coordinator writes a brief and stops. | The lead stays through the build and the read-back and can disagree with a builder's `ship`. | A brief cannot be accountable for the finished piece. |
| Discovery assumes someone to ask. | Every question can be answered by inference from the current site, examples or the cohort, with a tier and a confidence. Inferred beliefs are hypotheses and stay out of the copy. | Most trial runs start from a URL, and an outsider's reading of a site is often wrong. |
| Direction is chosen from written concepts. | Three first screens are rendered at phone and desktop width from dealt starting constraints, and a blind judge reads them before the lead decides. | Taste has to be exercised on something that can be looked at. |
| Six tests applied by the author. | Four checks applied to the render by a reader who has not seen the brief, led by a masked "whose is this?" test. | Prose tests reward fluent rationale. |
| Exactly one code broken, one trend refused. | No quotas. "Keep the convention" and "change very little" are legitimate results. | A fixed recipe is a template. Some sites are right as they are. |
| Nothing remembered between runs. | A ledger of what each run used, read by the deal. | Without memory, runs repeat each other. |
| Twelve roles, sixteen to twenty contexts. | About seven contexts by default, three on `--quick`. Send-backs capped. | The builders already own mechanical craft review. |
| Trends from a web scan. | The cohort as captured today, the generated baseline and the builders' own spent lists. Every verdict names where it shows. | Those sources are available and checkable. Trend press mostly is not. |

## Ways in

| Entry | What the user supplied | Run |
| --- | --- | --- |
| **Commission** | A brief, material and someone to answer | Stages 1 to 7. Ask once. |
| **From a current site** | A URL or a codebase | Stages 1 to 7 with the inference protocol |
| **From examples** | Sites they admire, or "like X for Y" | Stages 1 to 7. Relationships are borrowed, surfaces are not. |
| **From a market** | A product name and a category | Stages 1 to 7, with more marked as assumed |
| **Approved direction** | A comp, a design system, a locked `DESIGN.md` | Stages 1, 5, 6, 7 |
| **Critique** | An artifact and a question | Stages 1 and 2, then the read-back. No edits. |
| **Small fix** | One named defect | Outside this skill |

## The run

Seven stages. Each writes one file under `.design-soul/`. The lead rereads the soul statement and the intent card from disk at every gate.

| # | Stage | Who | Output | Gate |
| --- | --- | --- | --- | --- |
| 1 | **Intake.** Entry, medium, surface, authorisation. Material inventory. Installed builders and locked systems. Access available. Accessibility target, weight budget, life of the piece. | Lead | `intake.md` | Every claim and asset has a source. Absent proof is listed. |
| 2 | **Read.** Capture the subject, six to eight cohort sites and any examples. Sameness map with counts. The generated baseline. The builders' spent lists. | Field scout, then the lead looks at the captures | `field.md`, `captures/` | Conventions are counted and marked load-bearing or habit. Unreachable sites are named, never described. |
| 3 | **Soul and position.** The statement, filled only where evidence supports it. What is kept. The code broken or the reason none is. Verdicts on the moment, each naming where it shows. | Lead | `soul.md` | Paper pre-check, labelled self-review. Shown to the user once. |
| 4 | **Directions in pixels.** Deal constraints. Three blind sketchers render a first screen at 390 and 1440 with real copy. A blind judge reads them. The lead decides and writes the intent card. | Three sketchers, blind judge, lead | `directions/`, `intent.md` | The three first frames differ. The choice is recorded with what was given up. Restraint is an allowed outcome. |
| 5 | **Plan.** Storyboard as question, answer, evidence, form. Real copy. Asset inventory with sources. States, ordinary places, the one motion moment. | Lead | `plan.md` | Adjacent parts differ in form. Every picture has a source. Headings read as a story alone. |
| 6 | **Build.** One builder, its own pipeline. First screen first, gated on the render. Then the rest and the builder's sweep. | Builder | The piece, the builder's records | First-screen gate. Builder's verdict recorded as given. |
| 7 | **Read back, harden, finish.** Blind reader on masked renders. Task walker with a browser. Sort, fix through the builder, recheck. Detail pass. Ledger entry. | Blind reader, task walker, lead | `review.md` | The four checks. Checks that ran are listed with results. Misses are reported. |

Send-backs are capped at one per gate and two per run. `--quick` uses the lead, the scout and one blind reader, and takes its direction from the builder's own divergence step. `--deep` adds a second sketch round and a plan for testing with people.

### The four checks

1. **True**, first. Every fact on the page traces to user or subject material.
2. **Particular.** A fresh reader, shown the render with the name masked and a shuffled list of the cohort, says whose it is and why, then reconstructs who it is for and what it left out.
3. **Decided.** The reader can point to the largest choice and to something a typical page of this kind has that this one does not.
4. **Deep.** The idea is findable in an ordinary place the lead named in advance.

### Staying different from itself

- `scripts/deal.py` assigns each sketcher a source family, first-screen move, ground, density and type approach, avoiding recent ledger entries. One sketcher always starts from the subject's own material.
- The finished run logs its world, source, first-screen move, ground, accent, typefaces, device and broken code.
- Across a batch, the lead compares finished pieces for repeated ground, type class, first-screen move and device. A repeat is a defect unless the subject's material requires it.
- Statement lines are optional. There are no quotas on codes or refusals.

### Working without a client

1. **Capture** the subject's own pages and save their text. A page that cannot be reached is recorded as unreachable.
2. **Read as a self-portrait**, as a set of leads to check: largest type, navigation order, the main action's verb, who is quoted, the docs' vocabulary, what the changelog celebrates, where the voice is least polished, what only this site does.
3. **Answer the statement** with a tier and a confidence on every line: observed, inferred-high, inferred-low or unknown.
4. **Audit equity by proxy**: persistence, prominence and uniqueness in the cohort. Default to keeping.
5. **Never infer a fact.** Keep inferred beliefs out of the copy until the owner confirms them.
6. **Show the statement once** and continue. Mark the delivery as an unofficial concept.

### Reading the moment

Three inputs, in order: the cohort captured today, the generated baseline for this brief, and the installed builders' own lists of spent looks. Galleries and press are used when reachable. Each current gets a life stage and a verdict: keep the convention, ride, bend, refuse or ignore. Each verdict names the element where it shows and the audience it is for. The half-life of anything adopted is matched to the life of the piece. The dated snapshot in the skill is a fallback with an expiry.

## Working with Hallmark and Impeccable

One builder writes each surface, and one divergence step runs per surface. [Upstream revisions and source notes](research_notes/Design%20soul%20field%20guide/research-addendum.md#what-the-two-upstream-skills-already-own)

| Situation | Route | Notes |
| --- | --- | --- |
| New public page or site | Hallmark, custom route | Stage 4 is Hallmark's own "go wide, then choose" step, done in pixels. Sketches and copy are written inside Hallmark's first-screen and word budgets. Its Floor, gates, sweep and reviews stay in force. No theme is dealt. |
| Redesign with source, user agreed to Hallmark | Hallmark `redesign` | Hallmark forbids adding claims, sections or pictures. The position changes emphasis, order and what is shown. |
| Redesign from a live URL only | Hallmark build from scratch in new files, old page as inventory, brand-truth for real brand values | Delivered as an unofficial concept. |
| New product surface, user present and agreed the intent card | Impeccable `new-work`, direction pinned | `init` answers come from `soul.md` with tiers. |
| New product surface, headless | Impeccable `new-work` with its own roll | Design Soul skips stage 4 and supplies the reading before and the read-back after. |
| Bounded change to an interface | One Impeccable command | The intent card says what stays and what would make a polished result wrong. |
| Neither installed, or a document | The lead or the host's document tool, against a short floor | Least tested route. Said so in the delivery. |

When a builder asks intake questions and no user is present, the lead answers from the soul statement and marks the answers as inferred. Fixes after the read-back go back through the builder so its sweep still covers the result.

## What to inspect before delivery

Choose tests that could expose a specific failure on this piece. Record the setup, the expected and observed behaviour, the fix and the repeat result.

| Surface | Walk it this way |
| --- | --- |
| Website | The executed page at its shipping sizes. The first action by touch and by keyboard. A narrow crop, long copy, enlarged text, reduced motion and a slow or missing hero asset. Console errors and dead links. The share card, favicon and 404. For an LCP regression, trace discovery and paint, change the cause and repeat in the same conditions. Reflow at the equivalent of 320 CSS pixels. [LCP guidance](https://web.dev/articles/optimize-lcp) · [W3C reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) |
| App or interface | Entry, action, commit, back and return. Empty, loading, populated, invalid, success and interrupted states. Keyboard or assistive navigation, large text and the longest meaningful label. After a failed save: focus, kept input, recovery and the saved result after retry. |
| Document | The export at delivery size, read in order. Find a named detail. Inspect a difficult page break. Follow headings and links through the digital structure. For print: small type, captions, grayscale and the longest table or address. |

## The skill's files

```
skills/design-soul/
  SKILL.md                 the lead's role, eight rules, entries, the seven stages, delivery
  references/
    soul.md                the statement and the four checks
    inference.md           tiers, reading a site, cohort and examples, equity by proxy
    field.md               task walk, sameness map, the position
    zeitgeist.md           inputs, life stages, verdicts, dated snapshot
    world.md               the deal, sketches, judgment, the intent card
    composition.md         storyboard, copy, asset inventory, first-screen moves and gate
    builders.md            routes, one invention per surface, budgets, redesign rules
    critique.md            blind reader, task walker, sorting
    finish.md              detail pass, hardening, floor for a direct build
    agents.md              briefs to send
  scripts/
    deal.py                seeded starting constraints and the ledger
    capture.js             render a page at two widths and save its text
    genimage.py            illustrative image generation
  templates/soul.md
```

## Build sequence

| Milestone | Work | Acceptance |
| --- | --- | --- |
| 1. Independent review | Done. Findings and responses are in `reports/plan-review.md`. | Each finding accepted with a change or declined with a reason. |
| 2. Write the skill | Done in first form: `skills/design-soul/`. | A fresh agent can run a URL-only redesign from the files alone. |
| 3. Site trials | Fourteen live sites, each from its URL only, with an Opus lead: Permit.io, Phean.ai, Cerbos, Okta, and ten chosen for range. Before and after captured at the same sizes. Three sites also get a control: the builder alone with the same model. | Each run leaves a `.design-soul/` record and a rendered concept. Results go into a private side-by-side review, labelled as unofficial concepts. |
| 4. Read the trials | Compare across runs for repeated ground, type, first-screen move and device, and compare the three controls with their full runs. | Each observed miss is traced to an instruction and that instruction is revised. |
| 5. Controlled comparison | For held-out briefs: builder alone, builder plus soul statement, and the full run. Same model and comparable budget recorded as actuals. Masked matching by judges, order randomised. | Diversity and read-back results are measured against the control, and the arm that earns its cost is kept. |
| 6. Fixtures and worked example | Redo the mending workshop example under this method, including a failed check. Add an oral-history archive and an app-state fixture. | The example shows the statement, the sketches, the choice and the read-back. |
| 7. Verify the research | Open the load-bearing sources that were read only as search summaries. | Each claim the skill relies on is marked verified or hypothesis. |
| 8. Package | Validate frontmatter and links. Record upstream versions. | Every route is exercised or listed as untested. |

## How to tell whether the skill helped

| Question | Evidence that counts |
| --- | --- |
| Does the work belong to this subject? | A blind reader picks the subject from a shuffled cohort list with the name masked and points to why. |
| Is there a decision in it? | The reader names what was left out and the largest choice without reading the rationale. |
| Did the skill add anything over the builder alone? | On the control sites and in milestone 5, the full run beats the builder alone on the masked matching test, by judges who do not know which is which. |
| Do the runs differ from each other? | Across the trials, repeated ground, type class, first-screen move and device are counted, and compared with the same count for the controls. |
| Does it respect the person using it? | The task walk passes. Kept facts and wiring survive. |
| Is anything invented? | Every number, quote, logo and claim traces to the subject's own material. Inferred beliefs are absent from the copy. |
| Does the process earn its cost? | Agents, tokens and elapsed time are recorded per run. |

Agent judges can screen for sameness and regressions. They are the same model family as the makers. Claims about recognition or preference among the real audience need people from that audience, and nothing in this plan supplies them yet.

## Known limits

The trials redesign live sites from the outside, with no access to their owners, analytics or brand guidelines, so every soul statement in them is inferred. Inferred belief is the weakest link in the method. Seven of the fourteen trial sites are authorization or identity products and several others are famous for being plain, so the sample is narrow. Most of the practitioner and trend research behind the second and third revisions was read as search summaries, because the research sessions could not open the pages. Those parts are working hypotheses. The readers are the same model in fresh contexts, which removes anchoring on the brief and does not make them independent people. Hallmark and Impeccable change often, and the routes above are pinned to the revisions recorded in the addendum.
