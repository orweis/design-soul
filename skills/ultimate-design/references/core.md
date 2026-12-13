# Core: material, idea, signature object, sequence

This file carries the story half of the skill: the instructions that earned the highest scores for idea, cohesion and ending in six trial rounds, in a form that does not depend on any other skill being installed. The look half is in `look.md`, `wow.md`, `craft.md`, `graphics.md` and `ornament.md`.

## 1. Material: what the subject is made of

The idea is found in the subject, not brought to it.

Write ten facts. Each is something the subject has, does or has said. No adjectives: "fast" is not a fact; "p99 fell from 41 ms to 6 ms" is. Take them from the page, the documentation, the sample files, the changelog and the owner's own sentences.

Then mark three things.

- **The native object:** the one thing a visitor would recognise as *the* thing this subject handles. A timetable row, a seed packet, a tide table, a parcel label, a score, a lease with its terms.
- **Its states:** departed and arrived; sown and grown; low water and high; posted and signed for.
- **The sentence only they say:** a line from the subject that no rival would write.

Every page that scored 8 or 9 for novelty was built from the native object. None borrowed a look.

**Keep** what a regular visitor would miss, and remember that prominence is part of what you keep. A mascot that filled the old first screen and is a thumbnail in the new one has been retired without anyone saying so.

## 2. The idea and its tests

Write an idea as **truth → what the page does about it**, in fifteen words or fewer.

- "Every train in the timetable has a number → the page follows one train, stop by stop, to its terminus."
- "The harbour prints two high waters a day → the page rises and falls on today's four times."
- "Each seed lot is kept in a numbered drawer at −18 °C → the page is the cabinet, and one drawer is open."

These are invented to show the form. Do not take one: work from your own ten facts.

Write three candidates that differ in kind: one where the **layout** is the idea, one where the **material** is, one where a **behaviour** is. Prefer what things do over what they depict.

Test each on paper.

- **Phone.** Say it in one sentence to someone who cannot see the page. No colour names, no typeface names, no "clean" or "modern".
- **Swap.** Put the nearest rival's name on it. If it still fits, it is a style, not an idea.
- **Ten questions.** What does the idea make of a table, a button, a quotation, a price, an empty state, a picture, a section break, the footer, the phone layout and the last screen? Fewer than seven answers and it is a decoration for the first screen.
- **Literal.** A picture of the product's name or category (a shield for security, a Viking for a product named after one) is dropped or turned into a behaviour.

### The three-frame sketch

Sketch the two strongest candidates as rough HTML, three frames each:

1. the first screen, with the signature object in its opening state;
2. one frame from the middle, chosen to be the least promising content there is: a feature list, a comparison, a table of links;
3. the last screen, with the object answered and the action beside it.

**Choose by the middle frame.** An idea that works only on the first screen does not carry a page.

If the stronger idea fails only in the middle, try three repairs before dropping it: move the awkward block into a side column that keeps its old place; compress it into one calm block; move it below the ending. One trial page abandoned its best idea at this step when a side column would have saved it.

### The rules

Turn the chosen idea into five one-line rules and encode them as CSS custom properties.

| Rule | What it fixes |
|---|---|
| Shape | the one form or line the page is built from |
| Behaviour | the one thing elements do: point, stack, fill, file, strike through |
| Limit | what this page will not use |
| Signal | the one accent colour and the single meaning it carries |
| Voice | how the page speaks, with one sentence in that voice |

When a rule meets a brand asset or a convention, the asset wins inside its own territory. The brand's button stays the brand's colour.

**Break the rule once, at the wow screen.** The exception reads as an event only because the rule held everywhere else.

These five rules govern the idea. The look's own rules (the design code, the Look block, the Ornament block) come at step 4 and must not contradict them.

## 3. The signature object

The signature object is the native object, made large enough to be the picture and concrete enough to be understood without reading the paragraph beside it.

**Finding it.** Ask four questions.

- What would a visitor screenshot?
- What would they describe to a colleague?
- What makes it unmistakably this subject's, and no rival's?
- Can it change state?

The last question decides. An object that cannot change state gives you one good screen. An object with three states gives you a page.

**Make it concrete.** If the subject has a striking count, ratio or path, draw it to scale from the True list: one square for the part beside 590 for the whole; one spine per year; one bar for every month since the first. A drawing to scale is worth ten adjectives.

**Its three appearances.**

| Where | State | What it must do |
|---|---|---|
| First screen | opening | Stop the eye. It is the figure of the first screen, not a card beside the headline, and it is **drawn at full ink**: the question itself, fully drawn, never blank slots, a grey grid or an empty form. The one action is on this screen too. |
| Peak, by default 50–75% down | decisive | Be the strongest contrast on the page. Choose its kind: the one picture at full width; the thing the visitor can work; the object at a new scale; the fullest screen after open ones; the emptiest after full ones. **A number or quotation alone on a colour band is spent** (`wow.md`): use it only with a reason from a specimen. If a critic says the peak sits in the wrong place, move it. |
| Last screen before the footer | answered | Answer the first screen so the two read as a pair, **at a different scale or in a different role**: the whole shrunk to a stamp beside the action, the picture become a working control, the one item joined by all the rest. The one action is inside it. |

**It changes each time.** An object that returns three times at the same size, in the same frame, is a repeated illustration. Change its scale, its viewpoint or its job at each return.

Examples of the pair that opened and closed the best-scoring pages:

- a question at the top, answered in one word at the bottom;
- a route drawn with its last leg open, returned as a ticket for that leg beside the booking;
- "See it as it was", returned as "Keep it as it is" over a working form;
- a full shelf with one gap, returned as the missing volume in the visitor's hand.

**If it works, it must work without a click.** Critics and many visitors never touch it. Show the decisive state statically at the peak, so the story reads on a still page.

### The sameness check

Pages made by one method drift towards one look. Before settling, check the candidate against these. Each is allowed only when the subject demands it. With two of them, start the idea again. The look has its own, wider check: the category audit in `look.md`, whose do-not-use list includes these.

**First-screen habits**

- Text on the left and a dark code or product panel on the right, ending in a large ALLOW, DENY or `true`.
- A full-bleed painted scene with the headline in its sky.
- A large serif headline whose second line is italic or coloured.
- A centred headline, one sentence and two buttons.

**Whole-page habits**

- The page as a file, log or ledger, set from top to bottom in monospace.
- A line down the left edge with every section hanging from a dot.
- A hard cut to a dark ground at the turn, with one word at enormous size.
- A big number or pull quote alone on a colour band.
- A headline beside a grid or table shown empty, greyed or "pending".
- Bare 01/02/03 steps (numbering in the subject's own format is welcome: `ornament.md`), a dark band of statistics, a row of three boxed cards, a sliding logo strip, a closing call-to-action band.

The test for any of them: say what a visitor sees here that they would not see on the nearest rival's page built the same way. For authorization and identity products in particular, a verdict panel is the category's obvious demonstration. Stage the verdict as only this subject can (its own graph, its own file, its own register), or move it to the peak.

## 4. The sequence

A long page is read in time. Plan it as a row of frames before building any of them.

**The story, in six sentences**, about the visitor and the subject: Once… Every day… Until… Because of that… Until finally… Ever since…

- Assign each old section to a sentence. A section that completes none is cut, merged or moved below the ending.
- The old order is not an argument.
- "Every day" is where the internal-problem line belongs. "Until finally" is the peak. "Ever since" is the ending.

**The beat table.** One row per section.

| Column | What to write |
|---|---|
| Sentence | which of the six it completes |
| Objection | which objection it answers, and with what published proof |
| The idea here | the state of the signature object or motif in this section |
| Figure | the one largest thing |
| Picture | the claim, the job, the kind of graphic, and what it says that the words do not (`graphics.md`). A blank needs a reason |
| Devices | the one or two ornament devices used here; rich or quiet (`ornament.md`) |
| Ground, density | light or dark; open or dense |
| Emptiness | where this screen's one open region is |
| View | how the visitor sees the thing here: far, close, from the side, as a list, as one item |
| Height | in screens |
| Hand-over | how it passes to the next: a crossing element, a shaped edge, a ground hand-over, the running line, a folio |

Then check the table.

- **Six to eight rows.** Merge objections before adding a frame.
- **One motif appears in every section, in changing roles, and it is in a different state at the end than at the start.** A device from the Ornament block, returning as number, divider and marker, does this well. The same mark stamped in the same role on every section does not.
- At most one row in five has no Picture. No graphic form fills more than 40% of the rows.
- No two neighbours share a view.
- No two neighbours match on ground, density and height. If they do, change one or merge them.
- The turn is one section past the middle where the page changes register. Choose the kind from the subject: scale, viewpoint, medium, speaker, time, direction, the thing held back. A cut to dark is the most worn kind.
- At most one hard cut of ground.
- Cover the first row. Do the rest still describe this subject's page?

**Space** is in `craft.md`: one figure and one shaped emptiness per screen, the holes rule, grouping by distance before boxes, two or three vertical lines, a lead item in every row.

## The brief template

Copy this to `ultimate-design/brief.md` and fill it in order.

```
# Brief: <subject>

Kind of page: story | list | tool | mixture (say which part is which)

## Material (ten facts)
1.
Native object:
Its states:
The sentence only they say:

## Keep (amplify or carry; first-screen controls ticked off when built)
-

## True (fact — source)
-

## Art (the brand's own pictures, and where each appears)
Opening:        Peak:        Ending:

## Three lines
The one action (and how many exits the old first screen had):
The alternative / villain:
The problem — external:      internal (as copy):      philosophical:

## Idea
Three candidates (truth → what the page does):
Chosen, and why by the middle frame:
Rules — shape:   behaviour:   limit:   signal:   voice:

## Signature object
What it is:
Opening state (first screen), at full ink:
Decisive state (peak), and how its scale or role changes:
Answered state (ending), how it changes again, and where the action sits:
Sameness check:

## Look            (template in look.md)
## Look block      (template in craft.md)
## Ornament block  (template in ornament.md)
## Wow             (template in wow.md)

## Plan
Six sentences:
Objections and published counters:
Beat table (with Picture, Devices, Emptiness, View, Hand-over):
Counts — sections:   without a graphic:   commonest graphic form and its share:
Lost-character check (old graphic — kept where / replaced by):
First and last frames, as a pair:
Reference blocks — carried / compressed / moved:

## Pre-build check (twelve lines)

## Status
boards ready | draft, packet 1 ready | round 1 revised, packet 2 ready | round 2 revised, packet 3 ready | final
```
