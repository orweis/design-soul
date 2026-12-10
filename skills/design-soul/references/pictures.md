# Pictures: what the visitor is shown

A picture earns its place by being evidence or by carrying the idea. A picture that is neither is a sticker.

Read this file for every page, including the ones you expect to have no pictures. On pages made with this skill, pictures were the weakest part by a distance: most had none, and critics missed the product, the customers' marks and the old page's faces more than anything else that was lost. "The code is the picture" was true on perhaps a third of the pages that claimed it.

## Three things to settle before building

1. **The one picture only this subject could have.** A real view of the thing, a drawing made from its real data, or its own artwork. Name it in the score. If you cannot name one, say why the page is better without, in a sentence someone could disagree with.
2. **The thing itself, seen.** A page about a product shows the product: a real view from the live site, the documentation or the repository, at a size where it can be read, before the midpoint of the page. A page that describes an editor, a console or a diagram and never shows one has withheld the evidence.
3. **Proof that was on the old page.** Customers' marks, certification badges, portraits beside quotations, award marks. These are kept by default, as the real files, in one calm row or grid in the idea's manner. Setting customers' names as a paragraph of type loses the half-second recognition the marks gave. Drop them only with a reason from the subject.

## What to show

Work down this list and stop at the first that serves the idea.

1. **The subject's own material.** The real page, the real file, the real diagram, the real object. A working sign-in form. A chart from the product with its real axis. The owner's own photographs and drawings.
2. **A drawing made from the material.** A topology drawn in box characters. A decision trail set as type: `user:alice → viewer of doc:42 → ALLOW (via team:eng)`. A comparison drawn as two diagrams instead of a table of ticks. These are built in HTML, CSS and SVG, in the page's own type and colours.
3. **A made picture** (generated, or commissioned). Only when the idea needs a world that the material cannot give, and only under the rules below.

Rules for anything that shows the product:

- **Show a state, not a screen.** Every product picture contains at least one status, value or decision: RUNNING, ALLOW, 3 ms, Last used, No. 80,012. A status word in mono does more than a full dashboard.
- **Flat and at true scale.** No tilt, no glow behind it, no reflection.
- **Caption it like evidence.** A figure label or one sentence saying what it shows. A caption turns decoration into proof.
- **Drawings are plainly drawings.** A drawing never imitates a screenshot. Real captures are real.
- **Code and data on the page are correct.** A block of the subject's language parses. Line numbers count. An answer shown for a query is the answer the tool gives: run it, or say on the page that it is an illustration.
- **A drawing to scale is worth ten adjectives.** If the subject has a striking ratio, count or path (one square for the library beside 590 for its tests; a path through real relationships), draw it from the numbers on the True list.
- **Diagrams belong to the type system:** the page's mono, one or two line weights, and one signal colour kept for the failure or the refusal.

Names inside pictures matter. A demo project called "Maze War" and instances named "mumble" and "cassette-1" tell the reader a person built this. Placeholder names tell them the opposite. Use real names from the True list, or names with some life in them.

## One hand

Every picture on the page is made the same way: one medium, one palette, one kind of line, one crop policy. Before making any, write a four-line style guide in the score:

- medium and line (flat ink drawing, studio photograph, box-character diagram);
- palette (the page's ground, ink and signal, and nothing else);
- crop and frame (all full-bleed, or all at true proportions, or all in the same frame);
- what is never in them (people's faces, text, logos, anything from another style).

A page with a painted scene at the top, line icons in the middle and a photograph at the end has three hands.

Logos of other organisations are evidence, not pictures in the page's hand, and they do not break "one hand". Use the real files the subject's own page uses. Show them still, in one row or one grid, at even visual weight, in one tone if the subject's own page shows them that way. What to avoid is the belt sliding sideways under the first screen and the wall placed there because walls are usual. Where they sit and how many is a decision from the score.

Real screenshots and photographs the subject already uses are evidence too. "One hand" governs what you make: the drawings, the diagrams, the generated pictures, and how the evidence is framed and captioned.

## Labels the visitor reads

Honest labelling is required, and it is written for the visitor. "Example" beside an example record. "Illustration" under a drawing. "Prices as of 10 December" under a price. Once, near the first place it matters, in the page's voice.

What does not go on the page: your sourcing notes. "Not a real log." "Read from the home page on 10 December 2026." "Shortened from the sample in the docs." "A drawing, not a screenshot; the first three nodes are the ones on the current site." Critics read every one of these as a draft left in. Sources go in the True list.

## Pictures and space

- **Compose for the type.** Decide where the words sit before making the picture, and keep that area quiet in the picture. Text is never laid over texture, and never needs a scrim to be readable.
- **One figure.** A picture beside a headline is either the figure or the support. If both are large, they fight.
- **Nothing sits on a focal point.** No card, chip or caption over the face of a mascot or the centre of a scene.
- **A sequence beats a set.** The same object shown in three states down the page carries the story. Three different pictures decorate it.

## Making a picture

`scripts/genimage.py "<prompt>" out.png --size 1536x1024` makes one image.

- Write the prompt from the style guide: medium, palette as plain colour words, what is in frame, where the empty area is ("the upper left third is plain sky with nothing in it"), and what is absent ("no text, no letters, no logos, no people").
- **Look at every result at full size before using it.** Check for stray lettering, extra limbs, warped objects, a second style creeping in, and whether the quiet area is quiet. Regenerate or discard. An unexamined picture does not go on the page.
- No real person's face. No imitation of a named living artist. No remade logo. No picture that could pass for a product screenshot or a photograph of a real event.
- If the subject already has an illustrated world, extend that world in its own manner; do not start a second one.
- If the subject draws its pictures in code (a lattice, a graph, a diagram language), extend them in code.
- Ask for no lettering, signs, runes or interface text in a generated picture, and reject any result that has them.
- **Declining to generate is a result.** If nothing you can make serves the idea better than the subject's own material, use that, and say so. A full-bleed painted scene with the headline in the sky is not a default. Declining to generate is not the same as showing nothing: the three things at the top of this file still apply.

List every made picture in the summary, with its prompt.
