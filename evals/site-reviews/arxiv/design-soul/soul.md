# Soul statement: arXiv home page

Inferred run. Every line carries tier and confidence. Inferred lines are hypotheses: they steer emphasis and order, never copy.

## Shown once, for correction (headless: placed at the top of the delivery)

> **Who, when.** A working researcher opening arXiv first thing, on the way to today's new submissions in their own archive (hep-th, cs.LG, math), with a search or a submission close behind. *Tier 2, inferred-high: every archive row carries "new, recent, search"; listing pages are dated daily; Catchup exists.*
> **The job.** Get from the front door into one field's listing, or one paper, in a single step. *Tier 2, inferred-high.*
> **The one detail.** The archive code, the short name a field calls itself (astro-ph, cond-mat, hep-th, CoRR, q-bio), with new / recent / search beside it. *Tier 2, observed.*
> **The refusal.** No featured, trending or ranked papers, no pictures, no per-class counts. Casual visitors who want "what's hot" will miss it. *Tier 2, observed absence; that it is a belief is inferred-low.*

## The statement

| Line | Statement | Tier, confidence |
| --- | --- | --- |
| Who, when | As above. Before arriving they were in their inbox or a reference manager; today they use arXiv itself, its mailing, Catchup, and aggregators such as Hacker News (`captures/cohort/arxiv-listing-hn-*`) | 2 inferred-high; aggregators 3 observed |
| The job | As above, without naming a feature: "show me what is new in my field today", "find this paper" | 2 inferred-high |
| The belief | "arXiv is a free distribution service and an open-access archive … Materials on this site are not peer-reviewed by arXiv." Distribution, open access and neutrality, in its own words | 2 observed (the words); that neutrality is a held value rather than a disclaimer is inferred-low |
| The enemy | not supported by evidence; left out | none |
| The tension | Enormous scope (3.2 million articles, eight fields, about 150 categories) held on one plain page | 2 observed |
| The one detail | The archive code | 2 observed |
| Only-ness | "The only open-access archive whose front door is its full subject taxonomy, every archive named by its code and one step from that day's new submissions, for researchers who read their field daily." Substituted: Gutenberg (categories, no codes, no daily listing): false. Hacker News (one ranked list, no taxonomy): false. SQLite: false. bioRxiv, SSRN and OpenReview were not seen; their substitution is unchecked. | 2 / 3; competitor check incomplete |
| The refusal | As above, plus: no hero search pill, no subject cards with icons, no stats strip | 2 observed (what the page lacks) |
| The feeling, in order | 5 seconds: "this is arXiv, and my code is right there". 30 seconds: inside today's listing. Carried away: nothing stood between me and the papers | 5, inferred-low |
| Voice | plain, never chatty; exact, never cryptic beyond the field's own codes; neutral, never promotional. Welcome: "arXiv is a free distribution service and an open-access archive for more than 3.2 million scholarly articles" (theirs). Error: "No archive has the code you typed. Browse the full list below." (ours, for a future state) | 2 observed / lead's line |
| Equity | Logo, Repository Brown bar, bold codes, new / recent / search, blue links, the intro sentence, the subject search form (all proxy, not measured; `field.md`) | 2 proxy |
| Absent proof | Per-class counts, submission statistics, today's listing totals on the home page, member and funder names (only linked), usage figures | n/a |
| Life of the piece | Years; seen daily by the same people. Only slow currents apply | 5 prior |

## Three inferences the direction depends on

1. **Most visitors come to read one archive's new listing, not to browse the catalogue.** Overturned by: arXiv's own traffic showing search or abstract pages entered directly from outside dominate the home page's exits.
2. **The archive codes are recognised identity for this audience** (people call themselves "hep-th people"). Overturned by: a test where readers find their field faster by name than by code.
3. **The plain, link-dense page is read as trustworthy, not as neglect.** Overturned by: a survey of new or non-physics users who read the plainness as abandonment.

## Position

1. **Codes kept.** The Repository Brown bar with logo, Search, Submit, Donate, Log in. The intro sentence and the peer-review disclaimer, verbatim. The whole taxonomy on the home page, every group, archive and category, every link and every new / recent / search triple. The subject search form with its three buttons and their wiring. Blue links. About list and footer links. Text-only page.
2. **The code broken.** The page's own habit, shared with the cohort's text pages, of setting a list as running bullet paragraphs where the archive's code hides in parentheses after the name. Replaced by: the code as the key of each row, in its own column, aligned and set larger than the name, with new / recent as the row's first actions. Shows in: every archive row. The category convention of a discovery hero (search pill, featured items, covers) is not adopted; arXiv already refuses it and keeps refusing it.
3. **The claim.** Every field, by its own code, one step from today's papers. (Position for the layout; not copy. The copy stays arXiv's.)
4. **The demonstration.** The whole taxonomy visible as a system on the first screens: codes aligned down a column, so a researcher finds "hep-th" by shape before reading.
5. **The device.** The code column: archive codes in IBM Plex Mono (arXiv's own design-system mono; these are literal identifiers), aligned on a hard left edge, each one a link. At favicon size it is the logo's red X, untouched; in monochrome it is still a column of codes.

Claim, demonstration and device are one idea: the code is the door.

## Zeitgeist verdicts

Life of the piece: years. Audience for each verdict: returning researchers.

| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Discovery hero (big search pill, trending cards) | saturated in the generated baseline | `field.md` baseline; Gutenberg covers | refuse | first screen: the index starts immediately under one sentence and the form | arXiv distributes and does not rank; the need (orientation) is met by the code column |
| Plain text-list archive page | convention of this cohort, 3 of 4 | `field.md` sameness map | keep | the whole body | familiarity reads as reliability to this audience; it is fast |
| Mono type as brand voice | saturated (both builders' lists) | Hallmark `fonts.md`, snapshot | bend, narrowly | mono only on the archive codes, which are literal identifiers; labels and prose stay in Plex Sans | the codes are code; nothing else is |
| Cream paper, serif, clay accent "academic" look | saturated | snapshot; Hallmark gate 65 | refuse | ground stays white; accent is arXiv's own red from the logo, used once | it is the baseline's academic disguise, and not arXiv's material |
| Honour reduced motion, fast first paint, real product in view | expected | snapshot | ride | no motion at all; text-only page under 150 KB | daily use |
| Full-strength colour | rising | snapshot | ignore | n/a | arXiv's palette is Repository Brown, white and link blue; nothing to amplify |

The pointed refusal (no discovery hero) and the broken code (code as row key) are the same move: what replaces featuring is the index itself, made legible.

**Strongest reason this could be wrong:** the home page may not be where researchers start; many land on /list/ or /abs/ pages from mail and aggregators, which would make any home page redesign low-stakes, and the right result restraint. Evidence that would reopen it: arXiv's referrer data.
