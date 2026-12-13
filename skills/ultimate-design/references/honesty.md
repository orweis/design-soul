# Honesty: proof, brand assets and labels

The marketing skills this skill draws on ask for testimonials, specific numbers, guarantees and urgency. Often none is published. This file says what to do then. It also says how to treat the brand's own assets and what may be written on the page.

## What never appears

- An invented number, customer, quotation, testimonial, review score, award, logo or case study.
- An invented price, discount, guarantee, deadline, stock count or "N teams joined this week".
- A rounded-up or "improved" version of a real figure.
- A drawing made to pass for a screenshot, or a hand-drawn browser or device frame around a mock-up.
- A generated picture of a real person, or one that could pass for a photograph of a real event or a real product screen.
- A redrawn logo.
- Fear the organisation has not itself expressed: no scare copy about a threat it does not name.

If the design needs a fact you do not have, change the design. A section that wants proof which does not exist becomes a different section.

## The proof ladder

For each objection, work down this list and stop at the first rung you can stand on.

1. **A published result with its context:** a figure from the organisation's own case study or report, with whose it is. "300,000 users, 13,000 applications, one sign-in" with the customer named.
2. **A named person's published sentence,** verbatim, with their name, role and organisation as published, and their mark if the old page showed it.
3. **A fact you can check from public records:** the licence, the founding date, the number of releases, a public count, each with the date you read it recorded in the True list.
4. **A human-scale figure you derived from published numbers.** Allowed, with care: the arithmetic is shown in the summary, the page's wording does not claim more than the sum supports ("about one every 23 seconds"), and the summary marks it as your derivation.
5. **The thing itself, working or shown.** The real command, the real file, the real answer the tool gives when run. If you show an answer, run it. If it cannot be run where you are working, label the block "Example" and say so in the summary. This is the strongest proof many technical subjects have.
6. **The organisation's own strongest sentence,** quoted as theirs. A founder's line, a line from the owner's manual, the licence's blessing.
7. **A refusal or a limit, stated plainly.** What the product does not do, who it is not for, the small print set large. Candour is proof.
8. **Nothing.** The objection is left unanswered and the summary says so. This is better than rung zero.

## Feeling without invention

The page should make the visitor feel something. These are the honest sources that worked.

- **The internal problem, named once** in words the visitor would use, as a heading or a single line. It describes their situation; it does not threaten them.
- **The stakes shown as an event.** An agent refused, a revoked user turned away, a rule that flips an answer: the consequence happens on the page, using the product's real behaviour.
- **A real event the organisation itself marks:** an anniversary, a handover, a memorial. Carried as they wrote it.
- **One person, not a crowd:** a single named customer's published line alone on a screen does more than a wall of nine.
- **The visitor placed in the story:** the last row of the register is theirs, marked pending, beside the action.

Do not use: countdowns, limited places, "don't miss out", invented before-and-after stories, a composite "Sarah, a teacher in Denver".

## Examples and illustrations

- An illustrative example is allowed when it is plainly one: sample names with some life in them, a label such as "Example" in the page's voice, and behaviour that matches what the real product would do.
- Code and data on the page are correct. A policy parses. Line numbers count. An answer shown for a query is the answer the tool gives.
- A changing number (stars, counts, versions, prices) is recorded with its date in the True list. On the page, show the date only where a visitor would expect one ("Version 3.55.0, 7 December 2026"). Otherwise use wording that stays true ("more than 6,000").

## Brand assets

The brand's own things are kept and amplified. They outrank every skill's preferences, including this one's.

| Asset | Rule |
|---|---|
| Logo and wordmark | used as supplied or captured; never redrawn, recoloured only if the brand does so itself |
| Mascot or illustrated world | at no less prominence than on the old first screen; present at the opening, the peak and the ending where the art allows; extended only in its own manner |
| Brand colours, including gradients and purples | kept as the brand uses them; a skill's ban on "the AI gradient" does not apply to a gradient the brand owns |
| Typefaces | a face the brand chose and is known by (its wordmark face, a face named in its guidelines) stays. A system face or a framework default on the live site is a template habit, not identity, and may be replaced by a face derived from the subject (`look.md`) |
| Emoji, loud colour, wallpaper, clutter, plainness | if a regular would recognise the site by it, it is material; stage it with intent, do not tidy it away |
| A real person who is the brand's face | their existing photographs and drawings only; never generated, never pasted onto new material |
| Real product screenshots, customers' marks, badges | kept as the real files; they keep their own look |

Never leave less character than you found.

## Pictures you make

- First choice: the subject's own material. Second: a drawing made from its real data, in code, in the page's own type and colours. Last: a generated picture, only to extend an illustrated world the brand already has, in that world's manner.
- Look at every generated picture at full size before using it. Check for stray lettering, warped objects, a wrong count, a second style. Discard or regenerate.
- Everything you make is made one way: one medium, one palette, one kind of line.
- List every made picture in the summary with how it was made and its prompt.

## What is written on the page

Write for the visitor. These belong in the summary and never on the page:

- where you found something ("from the docs, read 10 December");
- that something is not real ("not a live system", "not a real log", "a drawing, not a screenshot");
- notes about the page's own honesty or method;
- instructions that read like a maker's aside ("Common links below").

What is allowed:

- a short label in the page's voice where a visitor could otherwise be misled: "Example", "Sample policy";
- one line in the footer for an unofficial concept: "Unofficial design concept. Not affiliated with <name>.";
- legal, licence and regulatory text, whole and visible, exactly as the owner wrote it.

## Motion and scrolling

- No library or script that changes the speed, direction or feel of scrolling. No pinned section that holds the visitor. No custom cursor.
- Every animation has a `prefers-reduced-motion: reduce` fallback that shows the finished state.
- Nothing essential depends on hover, on an animation finishing, or on scripting.
