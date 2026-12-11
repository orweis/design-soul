# Core: material, idea, signature object, sequence

This file carries the instructions that earned the highest scores in five trial rounds, in a form that does not depend on any other skill being installed. Where Design Soul is installed, its files say more; this file says enough.

## 1. Material: what the subject is made of

The idea is found in the subject, not brought to it.

Write ten facts. Each is something the subject has, does or has said. No adjectives: "fast" is not a fact; "p99 fell from 41 ms to 6 ms" is. Take them from the page, the documentation, the sample files, the changelog and the owner's own sentences.

Then mark three things.

- **The native object:** the one thing a visitor would recognise as *the* thing this subject handles. A policy file, a row, a file header, a catalogue number, a letter, a deal with its terms.
- **Its states:** allowed and denied; pending and answered; No. 1 and No. 80,012; this year's letter and the 48 before it.
- **The sentence only they say:** a line from the subject that no rival would write.

Every page that scored 8 or 9 for novelty was built from the native object. None borrowed a look.

**Keep** what a regular visitor would miss, and remember that prominence is part of what you keep. A mascot that filled the old first screen and is a thumbnail in the new one has been retired without anyone saying so.

## 2. The idea and its tests

Write an idea as **truth → what the page does about it**, in fifteen words or fewer.

- "Every answer is a path through relationships → the page is one check, walked to its answer."
- "One letter a year since 1977 → a shelf of 49 spines, and this year's stands apart."
- "Every database file opens with the same sixteen bytes → the page reads as that file, offset by offset."

These show the form. If one fits your subject, do not take it: work from your own ten facts.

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

**Choose by the middle frame.** An idea that works only on the first screen is a poster.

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

**Break the rule once, at the peak.** The exception reads as an event only because the rule held everywhere else.

## 3. The signature object

The signature object is the native object, made large enough to be the picture and concrete enough to be understood without reading the paragraph beside it.

**Finding it.** Ask four questions.

- What would a visitor screenshot?
- What would they describe to a colleague?
- What makes it unmistakably this subject's, and no rival's?
- Can it change state?

The last question decides. An object that cannot change state gives you one good screen. An object with three states gives you a page.

**Make it concrete.** If the subject has a striking count, ratio or path, draw it to scale from the True list: one square for the library beside 590 for its tests; 49 spines; one bar for every month since 1991. A drawing to scale is worth ten adjectives.

**Its three appearances.**

| Where | State | What it must do |
|---|---|---|
| First screen | opening | Stop the eye. It is the figure of the first screen, not a card beside the headline. The one action is on this screen too. |
| Peak, 50–75% down | decisive | Be the strongest contrast on the page, and the one place the rules are broken. Choose its kind: the one picture at full width; the thing the visitor can work; the one number alone; the fullest screen after open ones; the emptiest after full ones. |
| Last screen before the footer | answered | Repeat the first screen's composition at the same size and share of the screen, resolved, with the one action inside it. |

Examples of the pair that opened and closed the best-scoring pages:

- a question mark at the top, replaced by "yes" at the bottom;
- a table of three denied requests, returned as allow, allow, deny;
- "See a web page as it was", returned as "Save a web page as it is" over a working form;
- every row lit except the visitor's own, marked "Pending", beside the sign-up.

**If it works, it must work without a click.** Critics and many visitors never touch it. Show the decisive state statically at the peak, so the story reads on a still page.

### The sameness check

Pages made by one method drift towards one look. Before settling, check the candidate against these. Each is allowed only when the subject demands it. With two of them, start the idea again.

**First-screen habits**

- Text on the left and a dark code or product panel on the right, ending in a large ALLOW, DENY or `true`.
- A full-bleed painted scene with the headline in its sky.
- A large serif headline whose second line is italic or coloured.
- A centred headline, one sentence and two buttons.

**Whole-page habits**

- The page as a file, log or ledger, set from top to bottom in monospace.
- A line down the left edge with every section hanging from a dot.
- A hard cut to a dark ground at the turn, with one word at enormous size.
- Numbered 01/02/03 steps, a dark band of statistics, a row of three boxed cards, a sliding logo strip, a closing call-to-action band.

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
| Ground, density | light or dark; open or dense |
| Height | in screens |
| Hand-over | how it passes to the next: a shared line, something crossing the edge, the motif changed |

Then check the table.

- **One motif appears in every section, and it is in a different state at the end than at the start.** A mark stamped on every section in the same role is a decoration.
- No two neighbours match on ground, density and height. If they do, change one or merge them.
- The turn is one section past the middle where the page changes register. Choose the kind from the subject: scale, viewpoint, medium, speaker, time, direction, the thing held back. A cut to dark is the most worn kind.
- At most one hard cut of ground.
- Cover the first row. Do the rest still describe this subject's page?

**Space, in four lines.** One figure and one shaped emptiness per screen. Group by distance before boxes. Hang the page on two or three vertical lines. A gap of a third of a screen with nothing large beside it reads as a section that failed to load.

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
Opening state (first screen):
Decisive state (peak):
Answered state (ending), and where the action sits:
Sameness check:

## Plan
Six sentences:
Objections and published counters:
Beat table:
First and last frames, as a pair:
Reference blocks — carried / compressed / moved:

## Pre-build check (eight lines)

## Status
draft | draft, critique packet ready | revised | final
```
