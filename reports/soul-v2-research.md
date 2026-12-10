# What the research said, and what the skill now does about it

December 2026. This is the short version of the notes in `research_notes/soul-v2/`. It was written before round 3 and explains why the skill was rebuilt.

## Why we went back to research

After two rounds, an independent reader preferred most redesigns to the originals, but the pages still looked like competent pages with a good first screen. The owner's judgment was that they had no soul yet, and named four gaps: gestalt, empty space, a unifying theme, and a visual story from top to bottom.

A fresh art-director review of the round-2 pages (`round-2-art-direction-critique.md`) agreed and was more specific. Every page had a strong first screen and almost no second act. The idea appeared in two or three sections out of nine or ten. After the first screen, the old site's sections followed in the old order, at equal heights, in neat equal grids, separated by colour bands. Endings rarely answered openings.

The saved research the first skill was built from turned out to be thin on all four gaps. The word "gestalt" does not appear in it. About a quarter of the old skill's words shaped how a page looks. The rest was bookkeeping.

## What we looked at

- Thirteen research agents: gestalt, empty space, story arc, unifying theme, aesthetics studies, a mining pass over the saved research, the art-direction critique, and six analysts looking at well-regarded sites by category.
- About thirty reference sites captured and examined: developer tools, software, editorial and cultural, brand and commerce, and award listings.
- A measuring script run on nineteen of those sites and on the twenty-eight pages from rounds 1 and 2.

Most gallery and award sites could not be read from this environment, so the "top sites" come from the lists that could be read (Webby winners, CSS Design Awards, Hoverstat.es, several published "best of" lists) and from named practitioners' work. The notes say which is which.

## Findings

### 1. The idea comes from what the subject is made of

On every strong site, one idea could be named, and it came from the product's own material and not from a style.

- A database page that is a plain document: one typeface at one size, its topology drawn in box characters.
- A hardware page laid out as a technical drawing, each picture labelled as a numbered figure.
- A terminal's home page that is one terminal window.
- An error-tracking page that is a comic about bugs, with real error text drawn into the panels.
- A sign-in product whose first screen is its own working sign-in form.

The sites that looked generic, including two well-known ones in identity and security, had no idea that could be named.

Practitioners describe the same thing. Bob Gill's test is whether the idea can be explained over the phone. A style cannot be; an idea can. Strong identities are a few rules (one shape, one behaviour, one limit), and the rules reach the small things: table rows, buttons, footers.

### 2. Space separates composed pages from filled ones, but not by amount

Many ordinary first screens are two-thirds empty. What differs is whether the emptiness is one shape. On composed first screens, a quarter to nearly half of all the quiet area sits in one rectangle. On centred stacks it is about a sixth, spread as gutters round everything. This was the one measurement that separated the two groups in our sample.

The research on grouping is old and consistent. Grouping depends on the ratio between gaps, not their size. Distance groups more strongly than colour or shape. Borders added "to be safe" produce clutter. The number of separate regions on a page is the best single predictor of people rating it unattractive within half a second.

### 3. Strong pages change as you go down; stacks do not

Writers on film, comics, magazines and music describe the same structure: an opening, development, a turn, a peak at about two-thirds, and an ending that restates the opening. Few commercial pages have it. Those that do are the ones people single out. The two strongest brand pages run the scroll as a clock, with the ground colour moving in one direction because the product is about light. They give whole screens to one sentence. Their gaps between sections are twenty times the gaps inside them.

A plain observation from the same notes: several famous software pages are well-made stacks. Fame on a list does not track this.

### 4. Lists and archives are different

Index pages (an archive, a foundry, a studio's work) have no story and do not need one. Their identity is in the row, in one repeated framing device, and in one way of grouping held across the page. Their first screens show real content, never a promise of content.

### 5. Authorship of every block matters more than structure

One strong page keeps the textbook section order and still works, because every block was rewritten in its own voice and drawing hand. Each strong site also had at least one detail only someone who knows the subject would include: a demo project named after a 1973 game, a "Last used" badge on a sign-in button, a toggle that turns the marketing off.

### 6. The numbers are instruments, not gates

The researchers proposed about forty thresholds. When measured on the reference sites, most did not hold: admired pages have eighty-five boxes in two screens, sixteen rows of equal items, centred first screens. Only two readings separated the reference pages from our earlier builds: how concentrated the empty space is, and how often the ground colour changes (reference pages 0 to 5 times; our round-2 pages 6 to 13).

So the skill gives the designer two pictures to look at, a blurred first screen and a strip of the whole page, and treats the numbers as pointers.

## What changed in the skill

| Before | Now |
|---|---|
| Seven stages, about ten working files, ledgers and evidence tiers | Eight steps, one working file |
| A seeded deal of visual directions to avoid sameness | The idea is found in the subject's material, tested on paper, and chosen by how it handles the dullest section |
| Three full first-screen sketches | Two candidates, two frames each: the opening and a middle section |
| Source sections kept in the source's order | A six-sentence story; sections reordered, merged and cut to fit it |
| No plan for the page as a sequence | A beat table with a marked turn, peak, silent beat and ending |
| Layout rules about components | Emptiness placed before anything else; grouping by distance before boxes |
| Checks run by the lead on its own work | A critic with screenshots only, who must name three changes; at least one revision |
| No way to see the whole page at once | `look.js`: squint, strip and readings |

Kept from before: nothing false on the page, the list of what must be kept from the old page, the subject outranking the builder's defaults, and Hallmark and Impeccable as builders under direction.

## What is not established

- The thresholds in the notes are the researchers' own proposals unless marked otherwise.
- The reference set is about thirty sites chosen from what could be reached. It is not a ranking.
- Whether the rebuilt skill produces better pages is what rounds 3 and 4 test.
