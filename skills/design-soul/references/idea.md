# The idea, and the rules that carry it

## What an idea is

An idea is a statement about the subject that can be put into words, together with what the page does about it.

| | What it is | Can you say it on the phone? | Does it decide things? |
|---|---|---|---|
| Idea | a truth about the subject, and how the page acts on it | yes, in one sentence | yes: it tells you what a table row looks like |
| Style | a set of surface traits any subject could wear (Swiss, brutalist, editorial, dark and glowing) | only as adjectives | no |
| Mood | a feeling shown through collected pictures | no | no |

Write it as **truth → what the page does**:

- "Every sailing leaves at a printed minute → the page is the timetable, and today's next departure is the only large thing on it."
- "Each loaf takes three days → the page is those three days, left to right."
- "A database is a document you can trust → the page is a README, one size of type, diagrams drawn in characters."
- "The machine is the product → the page is its technical drawing; every picture is a numbered figure."
- "Bugs are funny until they are yours → a comic about bugs with the real product drawn into the panels."

Prefer an idea about what things **do** over one about what things depict. "The dough rests, then rises" gives you something for the diagram, the list, the hover and the section break. A picture of a loaf gives you one picture.

These examples are here to show the form. If one of them happens to fit your subject, do not take it: work from your own Material list.

## Finding it

1. Take the ten facts from the Material list. Mark the one that is true here and not true of the nearest rivals.
2. Widen it into something a visitor cares about. (Files stay in sync → the team stays in step.)
3. Write three candidates. Make them differ in kind:
   - one where the **layout** is the idea (the page is a ledger, a shelf, a drawing, a timetable);
   - one where the **material** is the idea (everything is built from the policy file, the row, the diagram);
   - one where the **behaviour** is the idea (things are struck through, filed, pointed at, filled).
   
   If the subject has a pictured world, or data that can be drawn, add a fourth where **one drawing** is the idea: a single picture built from the subject's real data that changes state down the page.
4. Test each one.

## Tests on paper

- **Phone.** Say the idea in one sentence to someone who cannot see the page. No colour names, no typeface names, no "clean" or "modern". If the sentence is only adjectives, there is no idea yet.
- **Swap.** Put the nearest rival's name on it. If it fits them as well, it is a style.
- **Ten questions.** What does the idea make of: a table, a button, a quotation, a price or number, an empty state, a picture, the break between two sections, the footer, the phone layout, the last screen? Count the questions it answers without strain. Fewer than seven, and it is a decoration for the first screen.
- **Sibling.** Read "This skill's own habits" at the end of this file. If your candidate is one of them, it must pass a harder test: say what a visitor sees that they would not see in a code block or a table on the old page.
- **Literal check.** If the idea is a picture of the product's name or category (a shield for security, beans for coffee, a Viking for a product named after one), drop it or turn it into a behaviour. A metaphor that has to be explained has failed; a metaphor that only illustrates has not started.

## The two-frame sketch

Sketch the two strongest candidates as rough HTML, two frames each: the opening, and one frame from the middle of the page, chosen to be the least promising content there is (a feature list, a comparison, a table of links). Capture both.

Choose by the middle frame. The first round of this skill produced pages whose idea lived in three of nine sections; the cure is to pick the idea that is still working on the dull content.

## The rules

An identity is a short set of rules, not a collection of assets. Write five, one line each.

| Rule | What it fixes | Example (the timetable) |
|---|---|---|
| Shape | the one form or line everything is built from | a column of times with a route line beside it; no boxes |
| Behaviour | the one thing elements do | every item sits at its minute; things that have left are greyed |
| Limit | what this page will not use | one type family; no cards, no icons, no gradient |
| Signal | the one accent and its one meaning | orange means "next to leave", and nothing else is orange |
| Voice | how it speaks | plain, in the present tense, with the minute: "The 07:40 is boarding." |

Then encode them. Put the shape, the signal and the spacing tiers in CSS custom properties, and name the classes after the idea, so that removing the rule visibly changes most of the page. If deleting your rule would change three components, it was decoration.

**Limits make the identity.** One or two type families. One accent with one meaning (act, new, allowed). A second signal colour only for its opposite (refused, failed). Any device you cannot trace to the idea is a competing idea: remove it.

When a rule meets a convention or a kept thing, the convention wins inside its own territory and the rule holds everywhere else. Visited links may stay purple. The brand's button may stay the brand's colour. Say so in the rule ("orange means next to leave; the button is the brand's green") and do not stretch the meaning to cover both.

**Vary one thing per section** (scale, direction, density or ground) and hold the rule still. **Break the rule once**, at the peak: the only place the shape runs full-bleed, the only struck-through line, the only colour. The exception reads as an event only because the rule held everywhere else.

## Where the idea has to reach

Fill this in the score before building. An empty line is a defect.

1. First screen
2. The navigation and its smallest control (the strongest pages studied shape the button, the menu or the cursor from the idea)
3. Something that tells the reader where they are in the page, if the page is long
4. Section headings
5. The break between sections
6. A list or table row
7. Buttons and links, with hover and focus
8. Numbers and data
9. Pictures: crop, frame, caption
10. Quotations and proof
11. The footer
12. The phone layout
13. The last screen

A motif counts when it comes back **in a different role**: the line that was a rule under the headline is an axis in the chart, a progress mark in the list and the underline of the last link. The same mark stamped on every section in the same role is a decoration.

## How ideas go wrong

- **Strong first screen, ordinary page.** Cover the first screen. If what remains could belong to anyone, the idea has not been used yet.
- **A new decoration per section.** A blob here, a grain there, a tilted card there. Many ideas, so none.
- **The idea is a colour.** A brand hue on buttons and headings is a limit, not an idea. It fails the phone test.
- **The idea is a borrowed look.** "Editorial" or "terminal" with no claim about the subject. It fails the swap test.
- **Yesterday's fresh move.** A full-bleed painted scene with the headline in the sky, a split first screen with an allow/deny panel, two-tone grey-and-black headings, a live counter. Each was distinctive once and is now what everyone reaches for. If your candidate is one of these, it needs a reason that comes from the subject.
- **The category's uniform.** For developer tools: dark page, gradient headline, glowing code panel, scrolling grey logo belt, grid of icon cards. The best pages in that category use none of them.
- **The reference block.** The feature table, the list of languages, the wall of customer names, the row of quotations. This is where the idea stops on most pages. Each one is redrawn in the idea's shape, or compressed into one calm block, or moved below the ending. None is left as a generic table in the middle of the story.

## This skill's own habits

Pages made with this skill, set side by side, turned out to share a shape that came from the skill and not from their subjects. Each of these is allowed when the subject demands it and suspect otherwise. If your page has three of them, start the idea again.

- **The page is a file, a log, a ledger or a record**, set from top to bottom in monospace. It follows too easily from "build from the native object" whenever the object is text. A builder's own list of worn-out defaults names it: label-and-value rows between hairlines, mono labels, a pale ground with one accent.
- **A line down the left edge with dots on it**, every section hanging from a dot.
- **A hard cut to a dark ground at the turn.**
- **One word at enormous size at the peak:** a verdict, a status, a number.
- **A struck-through list** to mean "you no longer have to".
- **No pictures at all**, with the code or the table standing in as "the picture".
- **Small grey notes that explain the page's honesty** under every block.

When the native object is text or code, the idea has to say what the page *does* with it that the old page's code sample did not. And the subject's prose, navigation and headings are still set in a text face: monospace is for the things a machine prints.
