# Skills map: what to take, what to ignore, what to do without

This skill uses other skills for the parts each did best in trial. Open only the section named. Do not run any other skill's full process, gates, scoring or document set.

**How to invoke.** If the skill is listed as available to you, invoke it by name and tell it which section you want. Otherwise read its `SKILL.md` at the path below and go to the named heading. If it is not installed at all, use the fallback and note that in the summary.

**Paths.** Design Soul: `/home/user/design-soul/skills/design-soul/`. Wondel.ai skills: `/home/user/wondelai/skills/<name>/SKILL.md`. Hallmark and Impeccable: wherever they are installed; in this repository, `/home/user/design-soul/.upstream/hallmark/` and `/home/user/design-soul/.upstream/impeccable/`.

**When two skills disagree,** this order decides: the True list and the honesty rules; then the brand's own assets; then this skill's signature rule and plan; then Design Soul; then the Wondel.ai skills; then a builder's defaults.

## Design Soul

| Step | Take | Ignore or override |
|---|---|---|
| 1 | `scripts/look.js` for captures, squint and strip. `references/material.md`: "Finding the material", "Keep", "True". | **"When the right change is small"** (the restraint clause) is overridden: every page gets a visible idea. |
| 3 | `references/idea.md`: "What an idea is", "Finding it", "Tests on paper", "The rules", "Where the idea has to reach", "This skill's own habits". | Its two-frame sketch becomes three frames here (add the ending). Its "start the idea again" at three habits is replaced by this skill's sameness check. |
| 4 | `references/score.md`: section 1 (six sentences), section 2 (the kinds of turn and peak, the ending), section 3 (tempo), section 4 (hand-overs). | Section 0's "restraint job". Section 2's "It is not the first screen": here the signature object is on the first screen in its opening state and peaks later. The silent beat is optional. Section 6's "No headline, sub-headline and button" is replaced by `list-pages.md`. |
| 5 | `references/space.md`, sections 1 to 4 and 8. `references/pictures.md`: "Three things to settle before building", "What to show", "One hand", "Making a picture". `references/builders.md`: the conflict table. | The three first-screen studies are optional. "Declining is a result" does not excuse a page with nothing to look at. |
| 6 | The strip, the squint and the phone capture, looked at. | `references/readings.md` and the numbers: do not chase them. |
| 7 | `references/fresh-eyes.md`, handed whole to the critic. `references/critique.md`: "The packet", "Revising". | |

**Fallback:** `core.md` in this skill carries the material, idea, signature and sequence instructions. For captures, take a first-screen, full-page and 390-wide screenshot by any means, and make the strip by cutting the full page into numbered screens. For the critic, use the questions in `process.md`.

## Wondel.ai skills

| Skill | Step | Take | Ignore |
|---|---|---|---|
| `cro-methodology` | 2, 4 | "Quick Diagnostic", the ONE-action row. "4. The O/CO Framework": the five objections, and counters placed where the objection arises. "3. Persuasion Assets" only as a prompt to search the organisation's own pages for proof it already has. | The nine-step process, funnel mapping, visitor surveys, ICE scoring, hypothesis and experiment design, sample sizes. Any proof that is not published. Urgency and scarcity patterns. |
| `obviously-awesome` | 2 | "Step 1: Identify Your Competitive Alternatives". "Step 5: Choose Your Market Category" in one line if the category is unclear. The trend-abuse warning under "Market Reference Points". | The full canvas, the team exercise, the positioning statement as page copy. |
| `storybrand-messaging` | 2 | "2. Has a Problem": external, internal and philosophical, and a specific villain. | Repeating the call to action after every section. "6. That Helps Them Avoid Failure" as scare copy. Guarantees and agreement plans that are not published. Making every page a seven-part script. |
| `made-to-stick` | 3 | "3. Concrete" and "4. Credible": the human-scale figure, the one example that proves the case, and the single core message from "1. Simple". | Scoring the message. "5. Emotional" and "6. Stories" where they would need an invented person or story: use `honesty.md` instead. |
| `top-design` | 3 | "Design Process" steps 1 and 2: name the signature moment and design it first. From "2. Layout & Composition": asymmetry and scale contrast, on the signature screens. | **Smooth-scroll libraries, scroll-driven pinning and custom cursors: never.** The bans on Inter, system fonts, purple gradients, pure black or white and emoji **never override a brand's real assets.** The 10:1 type ratio (five to eight is enough). Load choreography on every element. Both scoring methods. |
| `steve-jobs-design-review` | 6 | "3. Design Is How It Works": "Show me what happens when it fails." "5. Demo or It Doesn't Exist": review on the phone, at real size. "1. Simplicity": one sentence per screen, one primary button per view. | The scoring, the binary verdict format, the roadmap and product-line parts. |
| `refactoring-ui` | 5 | "1. Visual Hierarchy" and "2. Spacing & Sizing". | "Design in grayscale first. Add color last." where colour is the brand. "Two fonts max" where the brand or the idea needs a mono as a third. A centred hero as a default. |
| `web-typography` | 5 | Measure, line height, responsive sizes and font loading for body text. | Replacing the brand's faces. |
| `ux-heuristics` | 6 | The trunk test (what site, what page, where am I, where is search) and the phone menu. | The full severity-rated audit. "Cut half the words" applied to the owner's sentences, legal text or list content. |

**Do not invoke** `improve-website` as a journey: its tracker, gates, sign-offs, six documents and experiment backlog cost the most and changed the least. `high-perf-browser` and `design-everyday-things` are not needed for a static page; keep only "images sized, fonts loaded on purpose, nothing blocks reading".

**Fallback for all Wondel.ai skills:** the three lines in step 2 and the objection table in `middle.md` are enough. Step 6's checks are: the phone at 390 wide, the failure or empty state, every control working.

## Hallmark

Use it as the builder for a public page, under the brief.

| Take | Ignore or override |
|---|---|
| The `custom` route, with the idea, the rules and the plan given as the chosen direction. | **Its dealt theme and its own direction step.** One act of invention, already done. |
| Floor rules on tokens, `:focus-visible`, `prefers-reduced-motion`, overflow, and "Never an invented metric, testimonial, logo wall or case-study count." | Word and section budgets (about 80 words a screen, 450 words, six to nine sections) on lists, code shown as evidence, legal text and the owner's own sentences. |
| Its list of worn-out defaults, read at step 3 before the rules are written. | Any gate that would remove a brand asset: emoji, an eyebrow label, an italic word, a typeface, a colour on the Keep list. Report the open finding; do not "fix" it by cutting the subject. |
| The lint, run **once** to find real faults, fixed in one pass, then one confirming run. | Further lint passes. A clean lint bought by cutting the subject is a worse result than a noted override. |

**Fallback:** build directly. Declare colours and fonts as tokens, give every control a visible focus state, and check overflow at 390 wide.

## Impeccable

Use it instead of Hallmark only when the surface is an interface people work in, or a bounded change inside an existing product.

| Take | Ignore or override |
|---|---|
| Its craft floor, read before editing. Its distinction "Refinement preserves; redesign replaces." for deciding what a bounded change may touch. | Its own direction roll: give it the idea and rules as already fixed. |

**Fallback:** none needed.
