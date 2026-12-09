# Design Soul implementation plan

Design Soul is a creative-direction skill. It runs a design commission the way a small studio would: a lead who holds the idea from the first question to the last pixel, specialists who research, explore and criticise in separate contexts, and a builder who owns the files. Hallmark and Impeccable are the builders when they are installed. The aim is work with a point of view that a stranger can find on the page.

This is the second revision. The first stopped at a brief and a handoff. This one keeps that ownership boundary and extends the run through the build, the critique and the finish, adds a way to work from an existing site or a set of examples with nobody to interview, and adds an explicit stance toward current trends.

- [Key thinking: what the skill has to capture](reports/key-thinking.md)
- [Field guide to the 200 sources and their disagreements](reports/Design%20soul%20field%20guide.md)
- [Design judgment and art direction](reports/design-judgment.md)
- [Worked example of a complete commission](reports/mending-table-example.md)
- [Research review and first addendum](research_notes/Design%20soul%20field%20guide/research-addendum.md)
- [How working designers do it](research_notes/augment/designer-practice.md) and [the current moment and machine-made tells](research_notes/augment/zeitgeist-and-slop.md)
- [Independent review of this plan and the response to it](reports/plan-review.md)

## What changed from the first plan

| First plan | This plan | Why |
| --- | --- | --- |
| The coordinator writes a brief, names a builder and stops. | The lead stays through build, critique and finish, and can send a passing page back. | A brief cannot be accountable for the finished piece. The builders' gates test for machine-made tells and craft. They cannot test whether the page is about this subject. |
| Discovery assumes someone to ask. | Every discovery question can be answered by inference from the current site, example sites, the cohort or the family, with a tier and a confidence on each answer. | Most runs start from a URL. |
| Direction is a paragraph. | Direction is a soul statement with six tests, then a named world with a grammar. | "Premium and authentic" passes as a paragraph. It fails the tests. |
| Trends are absent. | A fresh scan and a ride, bend or refuse verdict on each current. | A piece is read against its moment whether or not the designer looked. |
| One reviewer. | Five reviewers with different questions, at three checkpoints. | A single reviewer finds what it was told to look for. |
| Differentiation is implied. | A sameness map of the cohort and one code deliberately broken. | Standing out is a budget and should be spent once. |

## Ways in

The skill reads the request and picks an entry. The depth follows from it.

| Entry | What the user supplied | Discovery | Depth |
| --- | --- | --- | --- |
| **Commission** | A brief, material and someone to answer questions | Ask once, in one message, only for what cannot be read | Full run |
| **From a current site** | A URL or a codebase, with or without a complaint | Read the site as a self-portrait, then the cohort | Full run, redesign rules |
| **From examples** | Sites they admire, or "like X but for Y" | Extract the relationship that makes each example work, never its surface | Full run |
| **From a market** | A product name and a category | Cohort first, then whatever the subject has published | Full run, more assumptions flagged |
| **Approved direction** | A comp, a design system or a locked `DESIGN.md` | Record the direction and its owner. No new concept. | Stages 6 to 9 |
| **Critique** | An artifact and a question | The artifact is the evidence | Stage 8 only, no edits |
| **Small fix** | A named defect | None | Reproduce, fix, recheck. One agent. |

A full run can be dialled down. `quick` keeps the soul statement, one concept, the hero gate and one combined review. `deep` adds a participant test plan and a second concept round. The default sits between them.

## The run

Nine stages. Each has an owner, a written artifact in `.design-soul/` and a gate that someone other than the author applies. A stage can send the work back to any earlier stage, and says which.

| # | Stage | Who | Artifact | Gate |
| --- | --- | --- | --- | --- |
| 1 | **Intake.** Classify the entry, the medium and the surface. Inventory the material. Detect installed builders and locked systems. Record what the user authorised. | Lead | `intake.md` | Every claim and asset has a source. Missing proof is listed as absent. The builder is chosen. |
| 2 | **Soul.** Find the person, the belief, the enemy, the tension and the one detail. | Lead, subject reader, audience reader | `soul.md` | The six soul tests on paper. Every answer carries its evidence tier. A stranger could argue with the statement. |
| 3 | **Field.** Walk the task on real alternatives. Map what the cohort shares. Scan the moment. Collect references from outside the category. | Cohort scout, zeitgeist scout, reference scout, in parallel | `field.md` | Codes are split into load-bearing and habit. Each current has a life stage and dated sources. |
| 4 | **Position.** Choose the single code to break, the claim nobody else can make, and the ride, bend and refuse verdicts. | Lead | Section of `soul.md` | The difference is one idea at three levels: claim, demonstration and device. A named famous asset is kept. |
| 5 | **World.** Three concept designers work blind from the same packet. The lead compares, picks and merges, then writes the art direction. | Three concept designers, lead | `world.md` | The concepts would produce visibly different pieces. The chosen world has a name, a source outside the category, a rule, a sanctioned exception and a place where it goes quiet. |
| 6 | **Plan.** Storyboard the whole: each part as question, answer, evidence and form, with pace marked and an ending. Specify three hero candidates from different moves. Name the states and the unglamorous places. | Lead, with an interaction or editorial specialist | `storyboard.md` | Every part answers a question the previous one left open. No two adjacent parts share a form. The idea appears in one ordinary detail. |
| 7 | **Build.** Hand the packet to the builder. Hero first, at two sizes, judged before anything else exists. Then the rest, then the builder's own sweep. | One builder per surface | The piece, and the builder's own records | The hero passes the swap test and the five-second test. The builder's verdict is recorded as given. |
| 8 | **Critique.** Five fresh reviewers each answer one question from renders and the brief. The lead sorts findings and the builder fixes the largest first. | Stranger, rival, sceptic, user, pedant | `review.md` | Every finding has a location, a consequence and a disposition. A preference never outranks a blocked task. |
| 9 | **Harden and finish.** Break it on purpose, fix, retest. Then the detail pass and the last soul check. | QA specialist, lead | `finish.md` | The checks that ran are listed with results. What did not run is said. The six tests pass on the finished piece, or the miss is reported. |

Stages 2 and 3 overlap in time. The cohort scout starts as soon as the task is known and is re-run if the soul statement changes the task. Stage 5 is skipped for a locked system and shortened to one concept on `quick`.

### The agents

Each agent gets a question, the inputs it needs and a boundary on what it may edit. Each returns the same short record: what it observed and where, what it thinks that means, the decision it implies and how to challenge it. Research and review agents never edit the piece.

| Agent | Question it answers | Must not |
| --- | --- | --- |
| Subject reader | What does this maker believe, show and already own, judging only from its own artifacts? | Invent a fact, or read competitors |
| Audience reader | Who arrives, from where, trying to do what, and what do they use today? | Write a persona without an observed episode |
| Cohort scout | Starting from the same task, what do six to eight alternatives do, claim and look like, and what do nearly all of them share? | Rank them, or recommend a look |
| Zeitgeist scout | What is current in this category and adjacent ones this quarter, and where is each current in its life? | Recommend adopting anything |
| Reference scout | Which three practices outside the category share a structure with this subject, and what relationship could be borrowed from each? | Bring a website from the same category |
| Concept designer, three of them | Given the packet, what is one world: name, source, opening, next beat, device, omission and weakness? | See another concept before submitting |
| Builder | Build the surface from the packet inside its own pipeline | Reopen the concept without saying so |
| Stranger | Shown the first screen for five seconds: what is this, who is it for, what would you do next? | Read the brief first |
| Rival | As the best competitor's design lead: what is weak, borrowed or easy to mock? | Suggest a redesign |
| Sceptic | Was this made by a machine? Name each tell and its location. Then: with the logo covered, whose is it? | Accept a clean lint as an answer |
| User | Do the task on a phone and with a keyboard, with long text, slow assets and reduced motion. Where did it stop you? | Comment on taste |
| Pedant | At detail size: rag, widows, punctuation, optical alignment, spacing rhythm, icon weight, states, focus, favicon, share card, 404 | Reopen the concept |

Where the host cannot spawn agents, the lead does each role in sequence, labels self-review as self-review, and does the blind steps by writing each concept to a file before reading the others.

### Working without a client

The inference protocol is the same for every entry that lacks a person to ask.

1. **Capture.** Render the subject's own pages at two widths and save the text: home, product, pricing, docs landing, about, careers, changelog, a founder post, the repository readme. For examples and cohort sites, the home page and the page for the same task.
2. **Read as a self-portrait.** Largest type, navigation order, the verb on the main action, who is quoted, the vocabulary of the docs, what the changelog celebrates, where the voice is least polished. Note the one thing this subject does that no peer does.
3. **Answer the soul questions** from that reading. Tag each answer with its tier: user, subject, cohort, family or prior. Give the observation it rests on and what would overturn it.
4. **Audit equity.** List every non-name element a returning visitor might recognise. Default to keeping. A redesign may drop one only with a stated reason.
5. **Never infer a fact.** A number, quote, logo, customer, certification or capability that is not in the user's or the subject's own material is absent, and the plan says so.
6. **Show the inferred statement once**, as a block to correct, and continue on it. A headless run stamps it into the delivery instead.

From examples, the scout names for each one the relationship that makes it work, such as "the price is the headline" or "the product is running in the first frame", and the lead applies a relationship to this subject's material. If the silhouette, wording, artwork and sequence of an example all survive into the result, the concept is rejected.

### Reading the moment

1. The zeitgeist scout searches at run time, in the category and in two adjacent ones, and returns dated sources. The reference file's snapshot is a fallback and carries its own date and an expiry.
2. Each current gets a stage: emerging, rising, saturated or fading, with the evidence for the stage.
3. The lead gives each a verdict tied to the soul statement. **Ride** what has become expected. **Bend** at most two rising currents that amplify the idea. **Refuse** one saturated current where the refusal will be seen.
4. The verdicts are checked against the life of the piece. A long-lived interface takes only slow currents.
5. The sceptic's review at stage 8 asks the slop question fresh, because each anti-slop fix becomes a tell once every tool applies it.

## Working with Hallmark and Impeccable

The integration is a handoff to installed skills, followed by a return. At run time the lead reads the chosen skill's entry point and supported scope. It inspects root design files before assigning writers. Hallmark treats an existing `design.md` or `DESIGN.md` as a locked system. Impeccable uses `PRODUCT.md` for product facts and `DESIGN.md` for lasting visual choices. One builder writes each surface. The world is invented once. [Upstream revisions and source notes](research_notes/Design%20soul%20field%20guide/research-addendum.md#what-the-two-upstream-skills-already-own)

| Situation | Invocation | What Design Soul passes | What comes back |
| --- | --- | --- | --- |
| New public page or site | Hallmark, custom path. The request uses its own word, `custom`, because silence deals a theme. | Material with paths, audience, the one action, the tone as an extreme, the world as the accepted idea, the storyboard as the content plan, absent proof | Picks block, hero review, sweep result, finish review word, the material ask |
| Redesign of a site whose source is available | Hallmark `redesign`, full depth, only when the user has agreed to Hallmark | The same packet, plus the equity audit as what must stay | Kept-wiring record, compare page, handoff block |
| Redesign from a live URL with no source | Hallmark build from scratch in new files, the old page as its inventory. Hallmark can only audit a bare URL. | The captured content as material, real brand values through its brand-truth step | As a new build |
| New product surface or replacement visual system | Impeccable `new-work`, with `init` first if `PRODUCT.md` is missing | Product truth for `init`. The world as pinned constraints for the direction contract. States and failure cases from the storyboard. | Captures, finish word, `DESIGN.md` from its documenter |
| Bounded change to an existing interface | One Impeccable command with a narrow target | The target, what stays, what would make a polished result wrong | That command's own check |
| Both on one commission | Hallmark owns the public page, Impeccable the app flow, with shared files assigned to one owner | The same soul statement to both, less of the world to the app | Each builder's findings kept separate |
| Neither installed, or a document | The lead or the project's document tool builds directly | The packet, and the built-in floor in `references/finish.md` | The same reviews, run by Design Soul |

Design Soul does not deal a Hallmark theme, write tokens, waive a gate or run a second concept round inside Impeccable. A builder's verdict is acted on inside that builder's rules. The lead's own tests are a separate judgment and can disagree with a `ship`.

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
  SKILL.md                 when to run, entries, the nine stages, gates, stopping rules
  references/
    soul.md                the statement, the six tests, discovery questions
    inference.md           tiers, reading a site, cohort and example inference, equity audit
    field.md               task walk, sameness map, choosing the code to break
    zeitgeist.md           scan method, life stages, verdicts, dated snapshot
    world.md               source, grammar, rule and exception, concept round
    composition.md         storyboard, hero moves and gate, section forms, pacing, endings
    builders.md            Hallmark, Impeccable and direct routes, what to pass and accept
    critique.md            the five reviewers, the record, sorting and disposition
    finish.md              hardening, the detail pass, the built-in floor
    agents.md              ready-to-send briefs for every agent
  templates/               intake, soul, field, world, storyboard, review, finish
```

`SKILL.md` stays short enough to read in full on every run. A stage loads only its own reference. The research notes stay outside the skill.

## Build sequence

| Milestone | Work | Acceptance |
| --- | --- | --- |
| 1. Independent review | A reviewer with no context reads this plan and the key thinking and reports what is unclear, unproven or over-built. Record the findings and the response in `reports/plan-review.md`. | Each finding is accepted with a change or declined with a reason. |
| 2. Write the skill | `SKILL.md`, the ten references and the templates. | A fresh agent can run a commission and a URL-only redesign from the files alone, and scales down correctly for a one-label fix. |
| 3. Site trials | Run the skill with an Opus lead on fourteen live sites: Permit.io, Phean.ai, Cerbos and Okta, plus ten chosen for range. Each run starts from the URL only. Capture before and after at the same sizes. | Each run leaves a complete `.design-soul/` record and a rendered page. Results go into a side-by-side review page with the soul statement and the code each run chose to break. |
| 4. Read the trials | Compare across runs for convergence: repeated layouts, palettes, typefaces or hero moves are a defect in the skill. | Each observed miss is traced to an instruction and that instruction is revised. |
| 5. Fixtures and blind comparison | Small briefs with source packets in `evals/design-soul/`, including the mending workshop, an oral-history archive and narrow fix tasks. Paired runs with and without the skill, same builder and budget, order hidden from the reviewer. | Critical tasks and factual checks pass in every fixture. Blind review can name a brief-specific improvement on both expressive briefs. |
| 6. Package | Validate frontmatter, names and links. Record upstream versions and remaining unknowns. | All promised routes have been exercised or are listed as untested. |

## How to tell whether the skill helped

| Question | Evidence that counts |
| --- | --- |
| Does the work belong to this subject? | With the name covered, a reviewer can say whose it is and point to the detail that tells them. The swap test fails. |
| Is there a decision in it? | The reviewer can name what was left out and a code that was broken, without reading the rationale. |
| Do fourteen runs look like fourteen studios? | Across the trials, no layout, palette, type pairing or hero move repeats without a reason in the soul statement. |
| Does the whole lead somewhere? | The reviewer can identify the opening claim, the next unanswered question and where to act, at shipping size and at the narrow size. |
| Does it respect the person using it? | The critical task and its recovery succeed. Kept facts and wiring survive. A flourish that slows repeat use counts against the result. |
| Is anything invented? | Every number, quote, logo and claim on the page traces to the subject's own material. |
| Does the process earn its cost? | Elapsed effort, agent count, duplicate edits and regressions are recorded. On a critique the diff is empty. On a small fix the changed surface stays small. |

An agent's review can screen for regressions and for sameness across runs. Claims about recognition or ease for the intended audience need people from that audience, and the trials do not supply them.

## Known limits

The trials redesign live sites from the outside, with no access to their owners, analytics or brand guidelines, so every soul statement in them is inferred and marked as such. Inferred belief is the weakest link in the method. The zeitgeist scan depends on what search returns on the day. The five reviewers are the same model in different contexts, which reduces anchoring and does not make them independent people. Hallmark and Impeccable change often, and the routes above are pinned to the revisions recorded in the addendum.
