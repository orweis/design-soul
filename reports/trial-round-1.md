# Trial round 1: critique and what changed in the skill

Fourteen sites were redesigned by fourteen lead agents following the skill as first built. Three more runs used Hallmark alone as a control (Permit.io, SQLite, Project Gutenberg). Outputs are in `evals/site-reviews/<site>/`: `before/`, `after/`, `design-soul/`, `summary.json`, and `control/` where one was run. This note is the review of those results by the session that commissioned them, looking at the before and after captures side by side.

## Verdict

The skill produced pages that are true, orderly, accessible and clean under Hallmark's lint. It did not produce pages with more soul than the originals. On the marketing sites it mostly produced less.

| Site | Round 1 result | By eye |
| --- | --- | --- |
| Permit.io | White page, "Allow" decision card, mascot moved to the close | **Worse in character.** The Akita in its castle is the one thing a visitor remembers and it left the first screen. Could be any authorization vendor. |
| Phean | A live request from an agent as the hero, on apricot | Good idea, plainly staged. The illustrated world (figures pushing a sun uphill) was dropped and nothing replaced it. |
| Cerbos | Yellow gate with one logged decision, Cerbie on the seam | **Better.** The only authorization page that used what only it owns. |
| Okta | White page, serif headline, blue block with a product image | Tidier and blander. Removing the generated people was right; nothing took their place. |
| Open Policy Agent | Slate field, input, policy and `{"allow": false}` | Clearer than before, and drab. |
| Casbin | Lavender page, the model file set as type | Honest idea, weak frame. Less presence than the purple original. |
| Keycloak | Sign-in screen on the facet banner, condensed headline | A fair improvement. Split layout. |
| OpenFGA | White page, green panel with a tuple and a check | **Worse in character.** The dot-grid artwork was the identity and it was removed. |
| SQLite | Tagline in the teal band, a working `sqlite>` prompt | **Better.** Uses only the subject's own material and gives it scale. |
| arXiv | Archive index with codes in a mono face | **Better**, quietly. |
| Hacker News | Seven accessibility-level changes | Correct restraint. |
| Berkshire Hathaway | One navy notice block, otherwise untouched | Correct restraint. |
| Ling's Cars | Dark, orderly deal board | **Wrong.** The site's soul is its noise. The redesign tidied it into a normal broker. |
| Project Gutenberg | eBook numbers as the device, olive on pale blue | Interesting device, uneasy colour. |

Four better, three right to leave alone, seven flatter or wrong.

## What went wrong, and why

**1. The method subtracts.** Every rule in the first version removes something: no invented facts, no spent looks, word budgets, keep conventions. Nothing required the result to be worth looking at. The leads followed the rules and arrived at white grounds, one accent block and a card. No run generated a single image although an image model was available and the brief allowed it.

**2. Character was not on the equity list.** The equity audit lists discrete assets (a colour, a mascot, a typeface). A world, a temperature or a habit of excess is not a discrete asset, so it was never marked as kept. Permit.io's lead kept the Akita by moving it to the bottom of the page.

**3. One idea, five times.** Permit.io, Cerbos, Open Policy Agent, OpenFGA and Casbin each opened on a real authorization decision or model file. Each lead reached it alone and each was right that it is true. Across the category it is the new default. Each run kept its own ledger, so the mechanism meant to catch this never saw it.

**4. The split hero.** Headline left, panel right, on a light ground: Permit.io, Okta, Keycloak, OpenFGA, Casbin, Cerbos. The deal varied source, ground and type. It did not vary composition enough, and the judge was the same agent as the sketchers.

**5. No blind check ran.** Agents started by this session cannot start their own agents. Every scout, sketcher, judge, blind reader and task walker was the lead reviewing itself. All fourteen reports say so. The read-back, the step the skill leans on most, produced no evidence in round 1.

**6. The builder won arguments it should have lost.** To get a clean lint, leads cut owners' copy (Okta: sixteen lines, including words on Hallmark's banned list), dropped sections (Cerbos: audience tabs, integrations, awards, comparison table, testimonials), trimmed real code (Open Policy Agent), and dropped a brand gradient (OpenFGA). Where the lead refused, the lint failed on legal text (Ling's Cars). The skill said to respect the builder's budgets and did not say what outranks them.

**7. Masking leaks.** The name sits in product screenshots, code samples, book covers and link titles. Several masked renders named the subject.

**8. Smaller faults.** The capture list assumed a software company. Sketch limits assumed a landing page. The dealt typeface overrode a kept one. Parallel runs overwrote each other's scratch files. Real competitors were often blocked by the network, so cohorts were substitutes.

## What the controls showed

Hallmark alone, given the same sites, dealt a theme: a dark editorial look for Permit.io, a cobalt bento for SQLite, an ink theme for Gutenberg. Those pages are more polished at first glance and belong to the subject less: Permit.io's control dropped the product name and the demo action. Design Soul's pages are closer to the subject and plainer. Neither is the goal. The goal is the subject's own character at the polish of the control.

## Changes made for round 2

| Finding | Change |
| --- | --- |
| 1, 2 | New `references/character.md`: a character ledger with three verdicts (amplify, carry, retire with a named replacement); a rule that the first screen needs a spectacle; licence and instruction to extend the subject's illustrated world with generated pictures; a human pass that adds three to five authored marks. New always-on rule 8. |
| 2 | `inference.md`: moving an asset off the first screen does not keep it. |
| 3 | `character.md` and `world.md`: the category's obvious demonstration is a convention; look at the batch's first screens before judging. Round 2 briefs name what each sibling did. |
| 4 | At most one sketch in three may use the split; one sketch must make the subject's world the hero. New hero move "stage the world" in `composition.md`. |
| 5 | `SKILL.md`: without subagents, do not self-run blind checks; prepare a packet and mark the check `not run, packet ready` for the parent to run. In round 2 this session runs the readers. |
| 1, 5 | New character check: a fresh reader compares old and new first screens, unlabelled, for care, memory and sameness. |
| 6 | `builders.md`: a precedence table. The subject's content, the owner's words, legal text and kept equity outrank builder budgets; use the builder's escape and record it. New always-on rule 9. |
| 7 | `critique.md`: mask names inside content; a fallback question when the content is the name; cohort lists carry real competitors even when unseen. |
| 8 | Capture list and sketch limits for non-software subjects; the deal yields to kept assets; private scratch folders. |

## Limits of this review

It is one reviewer's eye on fold screenshots, not a test with visitors. The "better or worse" column is a judgment. The sample is fourteen sites, half of them authorization products.
