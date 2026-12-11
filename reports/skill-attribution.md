# Skill attribution: which instructions earned the scores

11 December 2026

This report answers `evals/site-reviews/SKILL-ATTRIBUTION-BRIEF.md`. It covers 68 pages: 14 from round 2 (Design Soul v1.1) and 18 each from round 3 (v2), round 4 (v2.1) and round 5 (Wondel.ai skills).

**Sources.** The four score files and `scores-extra.json`; the 68 `metrics.json` evidence files; the final reviews; every `summary2.json` to `summary5.json`; the strips of 24 pages and the first screens of 8, which I looked at myself; and the skill files.

**Path shorthand.**

- `v1.1/`, `v2/` and `v2.1/` mean `/tmp/claude-0/s/639764481071/scratchpad/skill-versions/<version>/skills/design-soul/`.
- `wondelai/` means `/home/user/wondelai/skills/`.
- A page is written as site plus round, so "SQLite R3" is `sqlite/after3/`.

**How sure each claim is.** I mark claims in three ways:

- **Supported**: the scores show it, and the lead's summary says the lead followed the instruction.
- **Likely**: the scores show it, and the link to the instruction is my reading.
- **Hypothesis**: not testable from this data.

---

## 1. Summary: ten instructions for a combined skill

| # | Instruction | Source | Measure it moved | Evidence |
|---|---|---|---|---|
| 1 | Find the idea in the subject's native object and its states, not in a style. | v2 `references/material.md`, "Finding the material" | Novelty, idea | Named as decisive by 15 of 18 R3 leads. The five pages with novelty 8–9 in R3 were all built from the native object (SQLite's file header, Casbin's model file, Gutenberg's catalogue number, OPA's rule, the Archive's capture timestamp). |
| 2 | Sketch two frames, the opening and the dullest middle section, and "choose by the middle frame". | v2 `references/idea.md`, "The two-frame sketch" | Reach, cohesion | Named by 15 of 18 R3 leads and 17 of 18 R4 leads. Reach was 6.7 in R3 against 5.2 in both R2 and R5, which had no such test. |
| 3 | Write the first and last frames as a pair: the ending "restates the opening, changed". | v2 `references/score.md`, section 2 | Ending, cohesion | Ending rose from 4.6 (R2) to 7.4 (R3) and fell to 5.7 in R5, which has no such rule. Ending correlates with cohesion at 0.72. |
| 4 | "Design the signature moment first", made from the product's own object. | `wondelai/top-design/SKILL.md`, "Design Process" step 2 | Wow | Named by 17 of 18 R5 leads. No R5 page scored below 5 on wow; R4 had four pages at 2–4. |
| 5 | Name "the ONE action" and cut competing calls to action. | `wondelai/improve-website/SKILL.md`, "Intake" 1; `wondelai/cro-methodology/SKILL.md`, "Quick Diagnostic" | Compelling | Named by 17 of 18 R5 leads. 13 of 18 R5 pages scored 7 on compelling, against 5 of 18 in R3. |
| 6 | Name the visitor's internal problem and a specific villain, in one line of copy. | `wondelai/storybrand-messaging/SKILL.md`, "2. Has a Problem" | Compelling | The critics' evidence for compelling in R5 quotes these lines directly (Keycloak, Okta, Descope, AuthZed). |
| 7 | Give each middle section one objection to answer, using proof the organisation already publishes. | `wondelai/cro-methodology/SKILL.md`, "4. The O/CO Framework" | Compelling, cohesion of the argument | Named by 14 of 18 R5 leads. R5 cohesion was 7.0 although reach was only 5.2: the argument held even where the visual idea stopped. |
| 8 | Make the abstract claim concrete and human-scale, and draw it to scale from real numbers. | `wondelai/made-to-stick/SKILL.md`, "3. Concrete" and "4. Credible"; v2.1 `references/pictures.md`, "A drawing to scale is worth ten adjectives" | Wow, novelty | Berkshire R5's shelf of 49 spines (novelty 8, wow 7); SQLite's 590 squares in both R3 and R5; Archive R4's two squares. |
| 9 | Keep what a regular visitor would miss, at no less prominence, and extend the subject's own art in its own hand. | v2 `references/material.md`, "Keep"; v2 `references/pictures.md`, "Making a picture" | Novelty, pictures | Named by 15 of 18 R3 leads and 17 of 18 R4 leads. Its absence in R5 cost Archive, LINGsCARS, Permit and Okta 1–2 points overall. |
| 10 | A critic who sees only screenshots names three changes, and the lead revises once. | v2 `references/critique.md`, "The critic's questions" | Overall | Worth +0.8 overall in R3 (6.1 to 6.9) and +0.4 in R4 (6.3 to 6.7). R5 had no outside critic. |

**One instruction to remove**, because the evidence against it is as strong as the evidence for any of the ten: the restraint clause, "fix the measure, the spacing tiers, the phone layout and the contrast, and add nothing" (v2 and v2.1 `references/material.md`, "When the right change is small"). Every restrained page scored 2–4 on wow, in every Design Soul round. The same five sites, built under "one action" and "signature moment first", averaged 6.2.

---

## 2. What explains the split between Design Soul v2 and Wondel.ai

The brief's round means say v2 leads on novelty and cohesion and Wondel.ai leads on wow and compelling. Splitting the 18 sites into two groups changes that reading.

| Group | Round | Novelty | Wow | Cohesion | Compelling | Reach | Ending |
|---|---|---|---|---|---|---|---|
| 13 rebuilds | R3 (v2) | 7.3 | 6.5 | 8.1 | 6.4 | 7.2 | 7.9 |
| 13 rebuilds | R4 (v2.1) | 6.8 | 6.0 | 7.8 | 6.4 | 6.9 | 7.6 |
| 13 rebuilds | R5 (Wondel.ai) | 5.8 | 6.3 | 7.3 | 6.9 | 5.5 | 6.2 |
| 5 list pages | R3 | 6.0 | 4.6 | 6.0 | 4.8 | 5.4 | 6.0 |
| 5 list pages | R4 | 4.0 | 3.0 | 5.0 | 4.2 | 5.2 | 5.0 |
| 5 list pages | R5 | 6.0 | 6.2 | 6.2 | 6.0 | 4.2 | 4.4 |

The five list pages are SQLite, arXiv, Hacker News, Berkshire Hathaway and craigslist.

**What the table shows:**

- **Wondel.ai's wow lead comes entirely from the five list pages.** On the 13 rebuilds, v2 scored higher on wow (6.5 against 6.3). On the list pages Wondel.ai scored 6.2 against 4.6 and 3.0. *Supported.*
- **Wondel.ai's compelling lead is real on both groups, but small on rebuilds** (6.9 against 6.4) and large on list pages (6.0 against 4.8 and 4.2). *Supported for the list pages; the rebuild gap of 0.5 is at the edge of noise.*
- **v2's novelty and cohesion lead comes from the rebuilds**: novelty 7.3 against 5.8, cohesion 8.1 against 7.3. *Supported.*
- **Wondel.ai raises the floor; it does not raise the ceiling.** In R5, 13 of 18 pages scored exactly 7 on compelling and none scored higher. Wow in R5 ran from 5 to 7. No page in any round scored above 7 on wow or compelling.

**The cause, in instructions:**

1. Wondel.ai has no way to do nothing. `improve-website` asks every page for one action, and `top-design` asks every page for a signature moment. So a page of plain links still gets a first screen worth looking at.
2. Design Soul has a restraint clause, and its list-page rules say "No headline, sub-headline and button" (v2 `references/score.md`, section 6). On the pages where leads applied them, there was nothing for a critic to stop on.
3. Design Soul plans the page as a sequence with a matched ending. Wondel.ai plans a first screen and an argument. So Design Soul's rebuilds are one visual story and Wondel.ai's are one verbal argument that looks like a template after the first screen.

**How the four measures relate** (correlation across all 68 pages):

| | Idea | Reach | Tempo | Ending | Pictures | Finish |
|---|---|---|---|---|---|---|
| Novelty | 0.79 | 0.63 | 0.55 | 0.51 | 0.29 | −0.03 |
| Wow | 0.76 | 0.20 | 0.46 | 0.36 | 0.34 | 0.03 |
| Cohesion | 0.69 | 0.63 | 0.75 | 0.72 | 0.21 | 0.06 |
| Compelling | 0.67 | 0.26 | 0.47 | 0.41 | 0.21 | −0.04 |

- Wow and compelling move together (0.76) and barely depend on reach (0.20 and 0.26). One strong moment and a clear ask are enough.
- Novelty and cohesion depend on reach (0.63 each). The idea has to run down the page.
- Finish correlates with none of the four. Space and grouping are weak too (0.10 to 0.47).

So the two skill families are each good at one pair of measures, and the pairs need different things. That is the reason to combine them.

---

## 3. Per-measure analysis

### 3.1 Novelty

**Top:** SQLite R3 (9); Archive R3, OPA R3, Casbin R3, Gutenberg R3, OpenFGA R4 and Berkshire R5 (8).

**Bottom:** SQLite R4 (2); Hacker News R4 and Keycloak R2 (3); craigslist R3 and R4 (4).

**What the top pages share on the page:**

- The whole page takes the form of one object the subject owns:
  - SQLite R3 is laid out as a database file, with byte offsets in the margin from `SQLite format 3\000` to `^D`.
  - Casbin R3 is one `model.conf` edited down the scroll.
  - Gutenberg R3 counts catalogue numbers from No. 80,012 down to No. 1.
  - OPA R3 is one Rego rule from `default allow := false` to `allow if { … }`.
  - OpenFGA R4 draws the project's own sample store on its own dot grid.
  - Berkshire R5 is a shelf of 49 letter spines.
- The critics use the same phrase for each: it "could only belong to" this subject.

**What the bottom pages share:** the live page's layout with small repairs (SQLite R4, Hacker News R4, craigslist R3 and R4), or a familiar template with the idea in one place (Keycloak R2).

**The instruction behind the top pages.** v2 `references/material.md`, "Finding the material":

> "the native object: the one thing a visitor would recognise as *the* thing this subject handles (a policy file, a row, a railroad diagram, a book number)"

and "The best pages studied for this skill were each built from the native object."

**Evidence the leads followed it** (`summary3.json`, `skill_notes.helped`):

- SQLite R3: "material.md's 'native object' pushed me from adjectives to the file header".
- Casbin R3: "material.md's 'native object' pointed straight at model.conf".
- Gutenberg R3: "'native object' and 'states' pushed straight to the catalogue number and its four states … that gave the opening, the turn, the peak and the ending".

**The instruction behind the one Wondel.ai page in the top group.** Berkshire R5's lead credits three instructions together:

- `obviously-awesome`'s competitive-alternatives step, which "reframed the category from 'investor relations' to 'the owner's record'";
- `top-design`'s signature moment, which "produced the shelf";
- `made-to-stick`'s human-scale statistic, which "turned '49 letters' from a number into a drawn object".

**The instruction behind the bottom pages.** v2 and v2.1 `references/material.md`, "When the right change is small":

> "fix the measure, the spacing tiers, the phone layout and the contrast, and add nothing. Say in the score that this is a restraint job, and hold yourself to it."

SQLite is the clearest case. In R3 the lead built the file-format page (novelty 9, cohesion 9). In R4 a different lead had the same idea and dropped it. Its notes say: "material.md's restraint clause: it named this page exactly (a board of plain links visitors chose) and stopped me rebuilding it as a story." The R4 page scored novelty 2. *Supported.*

**Why R5 is lower on novelty on rebuilds (5.8).** The first screen is the product's own object, but the rest follows one sequence. I looked at eight R5 strips. Five open with a headline on the left and a product panel on the right, and six continue with numbered steps, a dark band, quotations or card rows and a closing call to action. `reports/trial-round-5.md` counts the same opening on nine of the ten identity and authorization pages. The critics use "familiar", "template" or "standard" for the page below the first screen in 16 of 18 R5 novelty notes. The cause is a missing instruction: no Wondel.ai skill says what the idea does below the first screen. *Likely.*

**Caution.** Novelty is the noisiest of the four. The same live page, scored by different critics across rounds, moved by 1.4 points on average and by 5 points in the worst case.

### 3.2 Wow

**Top (all 7):** Permit, Casbin, Phean and LINGsCARS in R2; Permit, OpenFGA, Archive, OPA, Phean, SQLite, Gutenberg and Okta in R3; OpenFGA and Phean in R4; Berkshire, Phean, Gutenberg, OPA, Okta, SQLite, Cerbos and AuthZed in R5.

**Bottom:** Hacker News R2 and R4, SQLite R4 and craigslist R4 (2); craigslist R3 (3); Berkshire R2, R3 and R4 and Hacker News R3 (4).

**What the top pages share:** one screen that the critic can name and would show someone. There are three kinds.

| Kind | Examples | Where it sits |
|---|---|---|
| A peak in the middle that breaks the page's rules once | `allowed: true` on the only green ground (OpenFGA R3); `false` at poster size (Casbin R3); the 1997 timestamp (Archive R3); the orange decision screen (Phean R3); "Denied" (Okta R3) | 50–75% down |
| A first screen made of a working product object | the register with an off switch (Okta R5); the verdict bar (OPA R5); the shelf (Berkshire R5) | First screen |
| The subject's own world at full size | the painted gate (Permit R2); the paisley wall (LINGsCARS R2); the clay hill (Phean R2 to R5) | First screen |

**What the bottom pages share:** all nine are list pages kept close to the live layout, six of them declared restraint jobs. None has anything larger than a headline.

**The instructions behind each kind:**

1. **The middle peak.** v2 `references/idea.md`, "The rules": "**Break the rule once**, at the peak: the only place the shape runs full-bleed, the only struck-through line, the only colour." And v2 `references/score.md`, section 2: "The peak … is not the first screen and not the closing call to action."
   - OpenFGA R3's lead: "Signal with one meaning plus 'break the rule once' produced the green peak, the strongest screen."
   - Phean R3's lead: "Score.md's 'show what the first screen held back' produced the best move: the small waiting line in the hero becomes the full-screen peak."
2. **The working first screen.** `wondelai/top-design/SKILL.md`, "Design Process": "**Design the signature moment first** -- not the header." Its test is "what will people screenshot, describe to a colleague, try to reverse-engineer, and what makes it unmistakably THIS project?" 17 of 18 R5 leads name it under `helped`.
3. **The subject's world.** v1.1 `references/character.md`, "The hero must be worth looking at": "it must have a **spectacle**: one thing at a scale or of a kind that the cohort does not have." And "**Use the subject's world at full strength.**" Keycloak R2's lead: "character.md's spectacle rule and 'stage the world' did the work round 1 missed."

**Why R4 fell to 5.2.** Two changes in v2.1, both *likely* causes:

- The restraint route was made an explicit choice at the top of the score (v2.1 `references/score.md`, section 0, "How much may change"). Five leads took it. Their pages average wow 3.0, and three of the five scored 2.
- v2.1 warned leads off the giant word and the dark cut. v2.1 `references/score.md`: "A single word at enormous size is one kind of peak, and on pages made with this skill it became the habit. Take it only when the subject has such a word." Those were the R3 peaks the critics remembered. On the 13 rebuilds wow fell from 6.5 to 6.0, which is inside noise but in the expected direction.

**Wow needs the moment and little else.** v1.1 pages scored 5.7 on wow with cohesion at 5.2. Its spectacle rule works alone.

### 3.3 Cohesion

**Top:** Casbin R3, Phean R3, SQLite R3, OpenFGA R4 and Descope R4 (9).

**Bottom:** arXiv R2, SQLite R4 and craigslist R4 (4); nine of the 14 R2 pages (5).

**What the top pages share:**

- One motif that changes state down the page: the file gains lines (Casbin), the ledger statuses advance and the sky goes from morning to night (Phean), the offsets count up (SQLite), the path lights (OpenFGA), the flow runs from Start to End (Descope).
- A last frame that repeats the first frame's composition with the answer filled in.
- The critic says the frames cannot be reordered: "so no frame could move" (OpenFGA R4), "you cannot reorder" (Cerbos R3).

**What the bottom pages share:** a strong first screen followed by the live site's sections in the live site's order (R2), or a directory (R4 list pages). The critics' phrase is "could be shuffled".

**The instructions behind the top pages**, all in v2 `references/score.md`:

- Section 1, the six-sentence story: "A page that keeps every source section in the source's order has not been scored."
- Section 3: "One motif appears in every section and is in a different state at the end than at the start: introduced, repeated, under strain, transformed, resolved."
- Section 2, the ending: "Write the first and last frames side by side in the score and make them a pair."

**Evidence the leads followed them:**

- OpenFGA R3: "The six-sentence story forced the merge of five end-of-page sections into one beat and moved the Docker command to the ending."
- Gutenberg R3: "The first/last frame pair produced the blank next-number ending, which I would not have invented otherwise."
- 10 of 18 R3 leads name the first-and-last pair under `helped`.

**The size of the effect.** v1.1 had none of these and scored 5.2. v2 added them and scored 7.5. This is the largest single move in the data: +2.3, on 14 common sites, with critic calibration stable (the live pages scored 4.1 and 3.5 on cohesion in the same two rounds). *Supported.*

**Why Wondel.ai still scored 7.0.** Its pages hold one argument: problem, proof, plan, ask. The critics' cohesion notes for R5 trace copy, not form: "One argument runs from 'Skip the release' … to 'Your next login change shouldn't wait for a sprint'" (Descope R5). The instructions are storybrand's seven-part script and cro's objection table. The R5 notes then add the limit: "the middle sections could be reordered." No R5 page scored 9.

### 3.4 Compelling

**Top (all 7):** LINGsCARS R2; Permit, OpenFGA, Archive, Cerbos and Phean in R3; six pages in R4; 13 pages in R5.

**Bottom:** craigslist R4 (3); Berkshire R2, craigslist R3, Hacker News R3 and R4, SQLite R4 (4).

**What the top pages share:**

- A named risk or pain, in plain words, before the ask.
- One action, placed beside the proof.

The critics' evidence quotes the copy:

| Page | Line the critic quoted | Instruction the lead credits |
|---|---|---|
| Keycloak R5 | "Login is the code you're most afraid of getting wrong" | "storybrand internal problem: produced the H2" |
| Okta R5 | "Your agents already have keys. Do they have owners?" | storybrand's problem levels; made-to-stick's Commander's Intent ("No agent without an owner") |
| Descope R5 | "Stop letting auth eat your sprints" | storybrand; made-to-stick scored the customer quotation above the headline and made it "the centre of the page" |
| AuthZed R5 | the tower of seven if-statements against one call | "obviously-awesome's competitive-alternatives step surfaced the homegrown if-statements as the real competitor, which became the villain section" |
| Berkshire R5 | the Buffett-to-Abel handover on the shelf | "ONE action … from 22 equal links to one letter" |

**The instructions:**

- `wondelai/improve-website/SKILL.md`, "Intake" 1: "what is the ONE action it should drive? (… a page with three CTAs has no goal.)"
- `wondelai/storybrand-messaging/SKILL.md`, "2. Has a Problem": "Define the problem at three levels — external (tangible), internal (emotional), philosophical (the injustice) — and personify it with a specific villain."
- `wondelai/cro-methodology/SKILL.md`, "4. The O/CO Framework": "Place counter-objections at the point of friction … not buried in FAQ."

**How Design Soul reached 7 when it did.** By showing the stakes as an event on the page: an agent denied (Permit R3, Cerbos R3 and R4, Okta R4), and the action placed beside the answered opening (OpenFGA R3 and R4). The critics' qualifier on nearly every Design Soul page is the same: "stays cool", "engineering-first", "intellectual rather than felt". Design Soul has no instruction about the visitor's feeling or about the ask. Its only rule for the action is negative: the peak "is not the first screen and not the closing call to action". *Likely.*

**The ceiling.** No page scored 8. The critics' note on the R5 pages at 7 is also "stays cool" or "persuades coolly". The skills asked for proof with feeling (testimonials, stories) and all 18 leads found nothing true to use. This is the gap in section 6.2.

### 3.5 Idea

**Top:** OpenFGA R3 and OPA R3 (9). Then 38 pages at 8.

**Bottom:** Keycloak R2, craigslist R3, SQLite R4 and Hacker News R4 (4); craigslist R4 (5).

**What the data says:**

- R3 and R5 tie at 7.6. Both skill families reliably produce an idea a stranger can name. Idea no longer separates them.
- The two 9s are ideas that are an action with a built-in answer: a check walked to `allowed: true`; a rule that starts closed and opens. Both come from v2 `references/idea.md`, "What an idea is": "Prefer an idea about what things **do** over one about what things depict."
- All five bottom pages are restraint pages or, for Keycloak R2, a carried-over layout. Critics scored idea at 4 because nothing visible had been decided.

**The instruction that failed.** v2 `references/score.md`, section 6: "The first screen shows real entries or the real navigation. It does not show a promise of entries. No headline, sub-headline and button." Applied to craigslist and Hacker News it removed the only place an idea could show. In R5 the same two sites scored idea 7 with a headline that is also the tool ("I'm looking for [a couch] in [the whole bay]", "Points ÷ time."). *Supported.*

### 3.6 Reach

**Top:** OPA R3 (9); Hacker News R2, Berkshire R2, OpenFGA R3, Casbin R3, Gutenberg R3 and OpenFGA R4 (8).

**Bottom:** arXiv R2, craigslist R3 and Hacker News R5 (3); eleven pages at 4: five in R2, two in R4 and four in R5.

**Round means:** R2 5.2, R3 6.7, R4 6.4, R5 5.2.

**What the top pages share:** the idea shapes the dull content. Casbin R3's language list is the same Enforce call in each language. OPA R3's adopters are a Rego set. (Hacker News R2 and Berkshire R2 score high because the unchanged list is the whole page.)

**What the bottom pages share:** a first screen with the idea, then generic sections. Critics called 6 of 18 R5 pages "poster".

**The instruction behind the top pages.** v2 `references/idea.md`, "The two-frame sketch":

> "one frame from the middle of the page, chosen to be the least promising content there is (a feature list, a comparison, a table of links) … Choose by the middle frame."

This is the most-cited instruction in the whole Design Soul data: 15 of 18 leads in R3 and 17 of 18 in R4. Casbin R3: "candidate A (page as CONF) died on the adapters list, B survived because the language list became the same call in each language."

**A cost of the same instruction.** It also killed SQLite's file-format idea in R4: "the 'page is one database file' idea looked clever on the opening and turned the link index into 24 boxed cells in the middle; it was dropped for that reason." The R3 lead solved the same problem by keeping the link list as a side column. So the test should say "fix the middle frame or drop the idea", not only "choose". *Likely.*

**The missing instruction in R5.** `top-design` says "Ship with restraint -- 3 things perfect beats 10 things mediocre", and nothing about the sections between the signature moment and the footer. `improve-website` gives the middle a job in the argument (objections) and no form. *Supported by the R5 reach mean of 5.2 and the critics' most common request, "carry the hero object through the middle".*

### 3.7 Ending

**Top:** OpenFGA R3, Cerbos R3, AuthZed R3, Okta R3 and Archive R4 (9).

**Bottom:** five R2 pages, SQLite R4, craigslist R4 and Hacker News R5 (3).

**Round means:** R2 4.6, R3 7.4, R4 6.9, R5 5.7.

**What the top pages share:** the last frame is the first frame, answered.

- AuthZed R3: the opening question returns with "?" replaced by "yes".
- Cerbos R3: the opening table of denied requests returns, answered allow, allow, deny.
- Archive R4: "See a web page as it was" becomes "Save a web page as it is", in the same panel.
- Okta R3: every line lit except the visitor's own, marked "Pending".

**What the bottom pages share:** a sign-up band, a link farm or a footer.

**The instruction.** v2 `references/score.md`, section 2: "The last section before the footer restates the opening, changed: the same words now answered, the same composition now full, the same object now in its final state." v2.1 added "It carries at least the weight of the opening: the same size of type, the same share of the screen."

**The critic step did part of this.** v2 `references/critique.md`, question 7: "Put the first and last frames side by side. Does the last answer the first?" OpenFGA R3's lead: "The critic caught what the self-check half-saw: the ending only echoed the opening in form. critique.md's 'last answers the first' question produced the best change of the round."

**The best endings are also the action.** Okta R3's "you: Pending" row holds the free trial. Cerbos R4's closing gate routes "You" to Try Cerbos. Archive R4's last frame is a working Save form. On these pages the ending rule and the one-action rule are the same screen. This is the combination to copy (section 5.1).

### 3.8 Overall

**Top:** OpenFGA R3, OPA R3 and Archive R4 (8).

**Bottom:** eight pages at 5: four from R2, craigslist in R3 and R4, and LINGsCARS and Hacker News in R5.

**What the top three share:** idea 8–9, reach 7–9 and ending 8–9 together. Overall correlates most with cohesion (0.72) and novelty (0.61).

**What kept every page at 8 or below:** in all three Design Soul rounds, space, grouping and finish sat at 5.7 to 6.4, and the critics' three changes were mostly about those. R5 was best on space (6.3) and finish (6.6) and it did not lift overall, because reach and ending fell.

**Archive R4 moved from 6 to 8 at revision.** The critic's first change was to fill the first screen's empty field; the lead moved the nine counts into it as a ranked column. That is instruction 10 in the summary.

---

## 4. Per-skill tables

### 4.1 Design Soul v1.1 (round 2)

| | Instruction | Where | Measure and evidence |
|---|---|---|---|
| **Keep** | "it must have a **spectacle**: one thing at a scale or of a kind that the cohort does not have" | `references/character.md`, "The hero must be worth looking at" | Wow 5.7 with no arc at all. Four R2 pages scored wow 7, a level R4 reached on only two. |
| **Keep** | The character ledger: "Amplify", "Carry", or "Retire, replaced by …. A retirement with no replacement is not allowed." | `references/character.md`, "The character ledger" | Kept mascots and worlds on the first screen (Permit, Phean, Cerbos, LINGsCARS). LINGsCARS R2 scored 7 on novelty, wow and compelling. The rule survives in v2 as the Keep list. |
| **Keep** | "Plan the ending as its own composition. It should return to the idea, not trail off into a sign-up band and a link farm." | `references/composition.md`, "Storyboard the whole" | The right rule, stated in one line with no procedure. Ending scored 4.6. It worked only when v2 made it a written pair of frames. |
| **Cost without effect** | Seven stages, a file per stage, evidence tiers, the seeded deal (`scripts/deal.py`) | `SKILL.md`, "The run"; `references/world.md`, "Deal the round" | Two leads report the deal "fought" the ledger. `reports/soul-v2-research.md` found about a quarter of the skill's words shaped how a page looks. |
| **Cost without effect** | Three sketchers render "the **first screen only**" | `references/world.md`, "The sketch" | The choice was made on first screens, so reach was 5.2 and critics called seven of 14 pages "poster". |
| **Harm** | "Use `scripts/genimage.py` to make new scenes in the subject's established style" and "Round one generated nothing … Do not repeat that." | `references/character.md`, "Making pictures" | 32 generated pictures. Seven first screens became one move, a painted scene with the headline in its sky. OPA got "a Viking world its project never claimed". Second picture hands cost cohesion (Okta, OpenFGA, LINGsCARS: "a second illustration hand"). |
| **Harm** | "'Change very little' is a legitimate result" | `SKILL.md`, rule 6 | Hacker News R2 was "pixel-identical" and scored wow 2. Berkshire R2 scored wow 4, compelling 4. |

### 4.2 Design Soul v2 (round 3)

| | Instruction | Where | Measure and evidence |
|---|---|---|---|
| **Keep** | "the native object", "the states", "the sentence only they say" | `references/material.md`, "Finding the material" | Novelty 6.9, idea 7.6. Named by 15 of 18 leads. |
| **Keep** | "Choose by the middle frame. An idea that only works in the first screen is a poster." | `SKILL.md`, step 2; `references/idea.md`, "The two-frame sketch" | Reach 6.7 against 5.2 in R2. Named by 15 of 18 leads. |
| **Keep** | The phone test and the swap test: "Put the nearest rival's name on it. If it fits them as well, it is a style." | `references/idea.md`, "Tests on paper" | Novelty. Critics named the idea unprompted on all 18 pages. |
| **Keep** | The six-sentence story; "The old order is not an argument." | `references/score.md`, section 1 | Cohesion 7.5 against 5.2. |
| **Keep** | "One motif appears in every section and is in a different state at the end than at the start" | `references/score.md`, section 3 | Cohesion. All five pages at cohesion 9 have it. |
| **Keep** | The turn, the peak that breaks the rule once, and the ending that restates the opening | `references/score.md`, section 2; `references/idea.md`, "The rules" | Wow on rebuilds 6.5, the highest of any round. Ending 7.4. |
| **Keep** | Keep list: "Prominence is part of what you keep." | `references/material.md`, "Keep" | Pictures and novelty. Named by 15 of 18 leads. SQLite R3: it "stopped me from moving Common Links below the fold". |
| **Keep** | "If the subject already has an illustrated world, extend that world in its own manner … If the subject draws its pictures in code … extend them in code." | `references/pictures.md`, "Making a picture" | Cohesion and novelty. Phean R3 used only Phean's own art; OpenFGA R3 and R4 drew on the project's dot grid. No second hand appeared in R3 or R4. |
| **Keep** | The screenshot-only critic with three changes | `references/critique.md` | Overall +0.8. Hacker News 4 to 7, OPA 6 to 8. |
| **Keep** | The True list; "A fact with no source does not go on the page." | `references/material.md`, "True" | No invented content in 36 pages. It also made pages better: Casbin's answers were run in PyCasbin and a wrong diff was caught. |
| **Cost without effect** | The readings from `look.js` compared with ranges | `references/readings.md` | SQLite R3: "the readings caught nothing the eye did not". Several leads report misreadings. The strip and squint images themselves were useful; the numbers were not. |
| **Cost without effect** | Hallmark's lint under the score | `references/builders.md`, "Their checks" | See 4.5. |
| **Cost without effect** | The story and turn template on list pages | `references/score.md`, sections 1–2 | Leads on arXiv, craigslist, Hacker News and Berkshire wrote filler for it. |
| **Harm** | "fix the measure … and add nothing" | `references/material.md`, "When the right change is small" | craigslist R3: novelty 4, wow 3. Berkshire R3: wow 4. |
| **Harm** | The recipe became a look: one line down the left, a hard cut to dark at the turn, one giant word at the peak, monospace throughout | `references/score.md`, section 2 ("the ground inverts", "the only hard cut"); `references/material.md` (native object, when the object is text) | Six authorization pages arrived at nearly the same page. Critics' "seen before" notes cite it (SQLite R3: "this year's developer-tool long scroll"). It did not lower R3's novelty scores, because each critic saw one page. It would lower them for a person who saw the set. *Hypothesis.* |
| **Harm** | "Declining is a result. If nothing you can make serves the idea better than type and space, use type and space" | `references/pictures.md`, "Making a picture" | Pictures 5.6, the lowest R3 score. At least four leads never opened the pictures guide. Archive R3, AuthZed R3, Permit R3 and Okta R3 scored 3–4 on pictures. |

### 4.3 Design Soul v2.1 (round 4)

| | Instruction | Where | Measure and evidence |
|---|---|---|---|
| **Keep** | "The thing itself, seen … at a size where it can be read, before the midpoint of the page." | `references/pictures.md`, "Three things to settle before building" | Pictures 5.6 to 6.3. Every rebuild shows a real view. Archive R4's real scans and thumbnails; Okta R4's console. Okta R4's peak is a real console screen and it scored compelling 7. |
| **Keep** | "A drawing to scale is worth ten adjectives." | `references/pictures.md`, "What to show" | Archive R4's lead: it "produced the peak (1T vs 130M squares) and kept it honest". Overall 8. |
| **Keep** | The table of eight kinds of turn and five kinds of peak, including "the one thing the visitor can work" | `references/score.md`, section 2 | Reduced the sameness. OpenFGA R4: "the turn table's 'direction' kind gave a turn that isn't a dark cut" (novelty 8, cohesion 9). AuthZed R4's peak is an edge the visitor cuts. |
| **Keep** | Reference blocks: "**carry** it, redrawn in the idea's shape … **compress** it … or **move** it below the ending" | `references/score.md`, section 1 | Descope R4: "Reference-block rule forced a decision for each list" (cohesion 9). Only one lead names it, and the critics still found generic middles on Cerbos, Permit, Phean and OPA. Right rule, weak uptake. |
| **Keep** | The ending "carries at least the weight of the opening: the same size of type, the same share of the screen" | `references/score.md`, section 2 | Ending held at 7.6 on rebuilds. |
| **Keep** | "A rough pass of the whole page … Run `look.js` and read the strip." | `SKILL.md`, step 5 | Named by 7 leads. OpenFGA R4: it "caught a real bug: CSS overrode the lit path's stroke, so the ending did not answer the opening". |
| **Keep** | "Write for the visitor." | `SKILL.md`, "Always" 8 | Finish. Fewer leaked notes than R3. |
| **Cost without effect** | "Three studies of the first screen" | `SKILL.md`, step 5 | Named by 7 leads as quick and useful, yet space fell from 6.1 to 5.7 and wow fell. No score moved. |
| **Cost without effect** | "This skill's own habits" list | `references/idea.md` | Batch sameness fell, but novelty did not rise (7.3 to 6.8 on rebuilds), since each critic sees one page. See Harm below. |
| **Cost without effect** | Dead-gap and left-edge readings | `SKILL.md`, step 6 | Space, grouping and finish stayed the lowest scores. |
| **Harm** | Restraint made a first-line choice: "**How much may change:** a rebuild, or a restraint job"; a restraint job "adds no section and no new device" | `references/score.md`, section 0; `references/material.md` | Five leads chose it. List pages: novelty 6.0 to 4.0, wow 4.6 to 3.0, idea 6.6 to 5.4. SQLite fell from N9 W7 C9 to N2 W2 C4. This one clause accounts for most of R4's drop against R3. *Supported.* |
| **Harm** | "If your page has three of them, start the idea again", with the giant word, the dark cut and the page-as-file on the list | `references/idea.md`, "This skill's own habits" | It removed the moves that produced R3's remembered peaks and supplied no stronger replacement. Rebuild wow 6.5 to 6.0, novelty 7.3 to 6.8. *Likely; both gaps are near noise.* |
| **Harm** | Contradictions the leads had to settle alone | several files | "show the thing itself" against "adds no device"; dated facts on the page against no sourcing notes on the page; a one-row phone header against kept banners. Listed in `reports/trial-round-4.md`. |

### 4.4 Wondel.ai skills (round 5)

| | Instruction | Where | Measure and evidence |
|---|---|---|---|
| **Keep** | "what is the ONE action it should drive? (… a page with three CTAs has no goal.)" | `improve-website/SKILL.md`, "Intake" 1 | Compelling 6.7. Named by 17 of 18 leads, most as the largest change. It also gave list pages a first screen: search in the hero on arXiv and craigslist. |
| **Keep** | "**Design the signature moment first** -- not the header." | `top-design/SKILL.md`, "Design Process" 2 | Wow 6.3 with a floor of 5. Named by 17 of 18. LINGsCARS: "without it the page would have been a clean, forgettable broker template." |
| **Keep** | The objection table: "Trust, Price, Fit, Timing, Effort", each counter "at the point of friction" | `cro-methodology/SKILL.md`, "4. The O/CO Framework" | Compelling. Named by 14. Keycloak: the persuasion-asset audit "made me look for proof the org already publishes. The case-studies page held the CERN figures that became the second screen." |
| **Keep** | "Define the problem at three levels — external … internal … philosophical … and personify it with a specific villain." | `storybrand-messaging/SKILL.md`, "2. Has a Problem" | Compelling. The lines critics quoted (section 3.4). |
| **Keep** | "What would customers use if we didn't exist?" | `obviously-awesome/SKILL.md`, "The Positioning Canvas" | Named by 12. It supplied the villain (AuthZed's if-statements) and the frame (Berkshire's "the owner's record"; Archive's "free public library"). |
| **Keep** | "Warning signs of trend abuse: your positioning only makes sense in light of the trend" | `obviously-awesome/SKILL.md`, "Market Reference Points" | Permit's lead used it to move "AI Era" out of the headline. One page; *hypothesis* that it generalises. |
| **Keep** | Concrete and human-scale: "Not '10TB of data' but 'every book ever written, 100 times'"; the Sinatra test | `made-to-stick/SKILL.md`, "3. Concrete", "4. Credible" | Wow and novelty. arXiv's "Nearly one new paper a minute" with the real curve; Berkshire's shelf; Keycloak's CERN line. |
| **Keep** | "Show me what happens when it fails." and review "on the target device" | `steve-jobs-design-review/SKILL.md`, "3. Design Is How It Works", "5. Demo or It Doesn't Exist" | Finish 6.6, the best of any round. Named by 12. It found real faults on Keycloak, LINGsCARS, Phean and Archive. |
| **Cost without effect** | The journey: tracker, six documents, gates, sign-offs, ICE scores, experiment cards | `improve-website/SKILL.md`, "Operating Rules" 1–8 | All 18 leads list it under `cost`. Permit: "The real changes came from four rules: one action, trend-abuse, concrete, and signature moment first." |
| **Cost without effect** | Phase 6 (`high-perf-browser`) and Phase 8 (`design-everyday-things`) on a static page | `improve-website/SKILL.md`, "Phases" | `high-perf-browser` is named under `helped` by none of 18. `design-everyday-things` helped 9, in small ways. |
| **Cost without effect** | Two scoring methods that disagree | `top-design/SKILL.md`, "Scoring" and "Quick Diagnostic" | Casbin scored 11 of 12 on one and 7.2 on the other. Self-review changed one thing per page. |
| **Cost without effect** | `web-typography` and `refactoring-ui` as full phases | `improve-website/SKILL.md`, Phases 3–4 | Helped 2 and 6 leads. They may account for the space and finish lead; those two scores do not correlate with the four measures. |
| **Harm** | "never Inter, Roboto, Arial, or system-ui"; "Purple-to-blue gradient hero … The 'AI gradient'"; "Any emoji in professional interfaces"; "Design in grayscale first. Add color last."; "Two fonts max" | `top-design/SKILL.md`, "Common Mistakes"; `refactoring-ui/SKILL.md`, "Core Principle" and "3. Typography" | Brand art stripped with nothing to stop it: Permit's Akita, Okta's gradient, LINGsCARS's Ling and wallpaper, craigslist's emoji, Archive's thumbnails. Pictures 5.5. LINGsCARS fell from N7 W6 C7 P7 (R4) to N5 W5 C6 P6. Permit novelty 7 (R3) to 5. Novelty on rebuilds 5.8. |
| **Harm** | No instruction for the page below the signature moment; "Ship with restraint -- 3 things perfect beats 10 things mediocre" | `top-design/SKILL.md`, "Design Process" 5 | Reach 5.2, ending 5.7. Six "poster" verdicts. The middle fell back on numbered steps, statistic bands and card rows on most pages I viewed. |
| **Harm** | "make the Direct CTA a visually prominent button … and repeat it down the page" | `storybrand-messaging/SKILL.md`, "5. And Calls Them to Action" | Conflicts with one action per view; most leads cut it to two or three. The endings it produced are call-to-action bands (ending 5.7). |
| **Harm** | "Smooth scroll is the foundation -- implement Lenis or Locomotive Scroll"; "minimum 10:1 between display and body" | `top-design/SKILL.md`, Pillars 5 and 1 | All 18 leads refused the scroll library. Leads landed at 5–8:1. No harm reached the pages, because the trial brief forbade scroll hijacking. Without that brief it would have. |
| **Harm** | Proof by testimonial, numbers, guarantees and urgency, with no fallback | `cro-methodology/SKILL.md`, "3. Persuasion Assets"; `storybrand-messaging/SKILL.md`, sections 3 and 6 | No lead invented proof; `cro-methodology` itself says "Never fabricate testimonials". The harm is the hole it leaves: the emotional and story parts of made-to-stick scored 3–5 in every lead's own tally, and compelling stopped at 7. |

### 4.5 Hallmark (`.upstream/hallmark`)

Used as the builder on 35 of the 36 pages in R3 and R4.

| | Instruction | Where | Evidence |
|---|---|---|---|
| **Keep** | "Never an invented metric, testimonial, logo wall or case-study count." | `SKILL.md`, "The Floor" 8 | Agrees with the True list. |
| **Keep** | The focus, reduced-motion and overflow rules | `SKILL.md`, "The Floor" 4, 6, 7 | Real faults fixed on first lint runs (18 to 24 FAILs per page). No critic score isolates this. |
| **Keep** | The list of worn-out defaults, read before the rules are written | Hallmark's Spent list, pointed to by v2.1 `SKILL.md`, step 2 | Descope R4: "Hallmark's Spent list read before the rules moved block labels out of mono capitals" (cohesion 9). Five R4 leads name a habits list as useful. |
| **Cost without effect** | "Fix every `FAIL`; fix or waive every `REFLEX`." | `SKILL.md`, "The Floor" 16 | All 18 R3 leads and 14 R4 leads put the lint under `cost`. First runs of 12–24 FAILs and 15–42 REFLEXes took several passes. Finish fell from 6.4 to 6.1 between R3 and R4, and it correlates with none of the four measures. |
| **Harm** | "About 80 words on any one screen"; "450 visible words at most"; "Six to nine sections" | `SKILL.md`, "The Floor" 13; "Build" | Against list pages and against code shown as evidence. Design Soul's `builders.md` had to override them on almost every page. |
| **Harm** | "none of it waivable": "an emoji as an icon", "Never one italic word inside a roman heading", "Never an eyebrow" | `SKILL.md`, "The Floor" 3, 9, 11 | Failures the lead could not honestly clear: craigslist's emoji, LINGsCARS's emoji in the owner's sentence, Permit's "HIPAA / GDPR / CCPA". |
| **Harm** | Hallmark's own direction step (a dealt theme) | `SKILL.md`, "Flow" 3 | Not used: `builders.md` says "Do not let it deal a theme." Had it run, it would have replaced the subject's idea with a theme. *Hypothesis.* |

### 4.6 Impeccable (`.upstream/impeccable`)

Used as the builder on one page in R4. The data cannot judge it as a builder.

| | Instruction | Where | Evidence |
|---|---|---|---|
| **Keep** | "Refinement preserves; redesign replaces." | `SKILL.md` | The right distinction, and one Design Soul lacks a clean version of. Untested here. *Hypothesis.* |
| **Cost without effect** | The craft floor read "immediately before any UI edit" | `SKILL.md`, step 3 | One page. No evidence either way. |
| **Harm** | None observed. | | |

---

## 5. Interactions

### 5.1 "Design the signature moment first" against the arc and ending rules

They conflict on one point and complete each other on the rest.

- **The conflict.** `top-design` puts the strongest screen first. v2 `references/score.md` says the peak "is not the first screen and not the closing call to action".
- **What each did alone.**
  - Signature first, no arc (R5): wow 6.3, reach 5.2, ending 5.7, six posters. The critics: "nothing later tops it" (LINGsCARS R5), "no second peak" (Berkshire R5).
  - Arc, calm first screen (R3 and R4): cohesion 7.5 and 7.1, and repeated notes that "the first screen is a quiet light page of code that only rewards a reader who already cares" (Casbin R3), "no first screen you would show someone" (Casbin R4), "the frame 1 hero is calm rather than arresting" (AuthZed R4).
- **Pages that had both** score at the top of both pairs:
  - Phean R3 (N7 W7 C9 P7): the boulder picture and a waiting ledger line open the page; the same line returns as the full-screen decision at the peak; the ending is "The next one is waiting."
  - OpenFGA R4 (N8 W7 C9 P7): the labelled graph opens; the path straightens at the peak; the last frame is the first with the path lit.
  - AuthZed R5 (N6 W7 C8 P7): the hero's giant `true` returns in frame 3 as `false` under "Revoked means revoked." It is the one R5 page where the signature moment comes back changed, and it has R5's joint-highest cohesion.
- **The combined rule the evidence supports:** design the signature object first; show it on the first screen in its opening state; bring it back at the peak in its decisive state; end on it answered, with the one action beside it. *Likely.*

### 5.2 One action against the Keep list

- R5's one-action rule cut competing exits and raised compelling. With no Keep list, it also cut what made pages recognisable.
- R4's Keep list ("List every link and control in the old first screen now, and tick them off") kept everything, and compelling was 5.8.
- The pages that managed both demoted without deleting: Berkshire R5 kept all 49 letters as the shelf and made one of them the action.
- The combined rule: one action is primary; everything on the Keep list stays reachable and is ranked below it.

### 5.3 The native object only works with the middle-frame test

- Native object without the test (R2's "subject's own object at ten times the expected size"): idea 6.9, reach 5.2.
- Both together (R3): idea 7.6, reach 6.7.
- The test without a fix path dropped a good idea once (SQLite R4, section 3.6).

### 5.4 The native object against the habits list

v2's "build from the native object" produced the page-as-file look when the object was text. v2.1's habits list then banned that look. For authorization products the two instructions pull against each other, and R3 leads said so. v2.1's own answer is the right one and should be the rule: "the idea has to say what the page *does* with it that the old page's code sample did not."

### 5.5 Restraint against "show the thing itself" and against the signature moment

v2.1 says both "adds no section and no new device" and "The one picture only this subject could have". SQLite R4's lead noticed and chose restraint. `top-design` has no restraint route at all, and on these five sites its pages scored 3.2 points higher on wow than the v2.1 pages. Berkshire R5 shows a third way: the page stays plain serif on paper, with one drawn object.

### 5.6 The objection table works only where proof is already published

Keycloak found CERN on the case-studies page. Berkshire, Hacker News and SQLite had nothing of that kind, and their leads fell back on the organisation's own words. The table needs a stated fallback (section 6.2).

### 5.7 Conflicts inside the Wondel.ai set

The leads resolved these themselves, in the same direction each time:

- `top-design`'s 10:1 type ratio against `web-typography` and `refactoring-ui`: leads chose 5–8:1 so the action stayed on the first screen.
- `refactoring-ui`'s centred hero against `top-design`'s asymmetry: leads chose asymmetry.
- `improve-website` rule 8, "No visual or copy change ships before the Phase 1 diagnosis produces evidence for it", against "design the signature moment first": leads tied the moment to a Phase 1 finding. Permit's lead called this "a rationalisation".

### 5.8 The critic against the score

In R4 the score guide forbade the peak in the closing frame, the critic asked for exactly that on LINGsCARS, and the lead followed the critic. The page went from 5 to 7. Where the two disagree the critic was right in this one case.

---

## 6. Gaps: what no skill covers

1. **Carrying the brand's own art through the page.** v2 says to extend the subject's world; v2.1 says to show the thing before the midpoint; Wondel.ai says nothing and its bans remove it. No skill says the brand's art should appear at the opening, the peak and the ending, in different states. Phean is the only site that did this in every round, because its artwork already came as morning, dusk and night. It scored wow 7 in all four rounds.
2. **Feeling without invented proof.** The skills ask for testimonials, stories and stakes. All 18 R5 leads refused to invent them, and no skill says what to do next. Compelling stopped at 7 on every page in every round, with the note "stays cool". The honest sources that did work: the organisation's own strongest sentence (Buffett's "our attitude is partnership"), a real event (the memorial band), a real named customer line already published (You.com's "15 minutes"), and a refusal shown happening (Permit's DENY).
3. **Keeping the idea alive in the middle.** Both families lose it there. v2.1's reference-block rule is the only instruction aimed at it, and one lead cited it. Wondel.ai gives the middle a reason (objections) and no form. Nobody combines them: each middle section answers one objection *and* is drawn in the idea's shape.
4. **A first screen that is both calm enough for the arc and strong enough to stop on.** Design Soul's first screens are called "quiet" and "calm"; its rule is that the peak is not the first screen. Nothing says the first screen needs its own stop.
5. **A plain page that still shows one idea.** The restraint clause permits a page a stranger reads as unchanged. Nothing says what the minimum visible move is. Berkshire R5 suggests it: keep the voice and the plainness, and add one object drawn from the subject's own records.
6. **The page with no sale.** Six sites sell nothing. `improve-website` assumes a funnel; the Archive lead "had to guess whether the ONE action is search or donate". No skill ranks a use action against a support action.
7. **Two audiences on one page.** Okta, AuthZed and Descope serve self-serve developers and buyers who talk to sales. No skill covers it.
8. **Sameness across a set of pages.** Each skill has its own house look: v1.1's painted scene, v2's file with a dark cut, R5's headline-left and panel-right followed by numbered steps. Only v2.1 names its own, and only for itself. The single-page critic cannot see this, so no score measures it.
9. **Space, grouping and finish.** These were the lowest nine-set scores in every Design Soul round and the subject of most requested changes. Three rounds of instructions did not move them. They also do not correlate with the four measures the user now cares about, so this gap matters less than it looked.
10. **The phone menu.** Critics raised it in 11 of 18 R5 reviews and on most R3 pages.
11. **Interaction.** Critics score static screenshots. Working parts (OPA's Evaluate, AuthZed's revoke, Casbin's switches) were not judged as working. Whether a working signature moment earns more than a drawn one is unknown.

---

## 7. Honest uncertainty

**What the scores support:**

- The four extra measures were scored consistently across rounds. Each round's critics also scored the live pages, and those means barely moved: novelty 3.7 to 4.2, wow 3.4 to 3.5, cohesion 3.5 to 4.1, compelling 4.1 to 4.5. So round differences are not a change in how hard the critics marked.
- A single page's score is uncertain by about ±1. The same live page, scored by different critics, differed by 0.8 to 1.4 points on average, and by up to 5 on novelty.
- With 18 pages, a difference between round means of about 0.5 or more is probably real. Smaller differences are not.
- Real by that test: cohesion R2 to R3 (+2.3); ending R2 to R3 (+2.8) and R3 to R5 (−1.7); reach R3 to R5 (−1.5); novelty R3 against R5 on rebuilds (−1.5); everything about the list pages (gaps of 1.2 to 3.2); compelling R5 against R3 overall (+0.8).
- Not distinguishable from noise: wow R3 against R5 on rebuilds (6.5 against 6.3); R4 against R3 on rebuilds for any measure (gaps of 0.0 to 0.5); overall R3 against R4.

**What is my reading, not a result:**

- Every link from a score to one instruction. The rounds changed many instructions at once, so no instruction was tested alone. The leads' own notes are the best evidence, and leads may credit the instruction they remember, not the one that worked.
- The counts of leads who "named" an instruction come from keyword matches on `skill_notes.helped`. They are close, not exact.
- That the habits list lowered wow in R4. The gap is 0.5.
- That the middle-frame test should have a "fix it" branch. It rests on one site.

**Things that differ between rounds besides the skill:**

- R5 had no outside critic and no revision. Its fair comparison on the nine-set scores is the R4 draft (6.3), which it matched (6.4). The extra measures were scored only on final pages, so R5 is at a disadvantage there of perhaps half a point.
- R2 had 14 sites; the others had 18. On the 14 common sites the picture is the same (novelty 5.6, 7.1, 5.9, 5.9; cohesion 5.2, 7.6, 7.0, 7.0).
- Partway through R4, critics moved to a lower effort setting.
- In R3, two examples in the idea guide matched arXiv and Gutenberg almost exactly, which gave those leads their idea. Gutenberg R3's novelty 8 is partly the example's.
- Leads in R3 to R5 were told not to open earlier attempts. Several pages still reached the same idea in different rounds (SQLite's 590 squares; OpenFGA's path), which suggests the subject, not the skill, supplies some of it.

**What this data cannot answer:**

- Whether a person would score the restrained pages as the critics did. A critic asked to score "idea" and "wow" from a screenshot will mark an unchanged page down. A regular visitor might not. The finding is that restraint fails on these measures, which are the ones the user has said matter.
- Whether the critics, who are the same model family as the leads, reward what the leads find easy to make.
- Anything about pages in use: clicks, reading, return visits.
